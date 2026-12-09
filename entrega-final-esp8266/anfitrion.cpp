// Adaptador de la API mínima de Arduino para ejecutar el mismo setup en Linux.
#include <chrono>
#include <cstdio>
#include <iostream>
#include <poll.h>
#include <string>
#include <unistd.h>
using namespace std;
struct String : string {
  using string::operator=;
  bool endsWith(string suffix) const {
    return size() >= suffix.size() && compare(size()-suffix.size(), suffix.size(), suffix)==0;
  }
};
unsigned long millis() {
  using namespace chrono;
  return duration_cast<milliseconds>(steady_clock::now().time_since_epoch()).count();
}
constexpr int LED_BUILTIN=13, OUTPUT=1, HIGH=1, LOW=0;
int led=0;
void pinMode(int,int) {}
void digitalWrite(int,int estado) { led=estado; }
struct Puerto {
  void begin(int) {}
  int available() { pollfd fd{0,POLLIN,0}; return poll(&fd,1,5)>0 && (fd.revents & POLLIN); }
  char read() { char c=0; ::read(0,&c,1); return c; }
  void print(const char* s) { cout << s << flush; }
  void println(const char* s) { cout << s << "\r\n" << flush; }
} Serial;
#include "Conectividad/Conectividad.ino"
int main() { setup(); cerr << led; return led ? 0 : 1; }
