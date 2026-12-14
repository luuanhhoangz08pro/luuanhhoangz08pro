// Minimal local TCP example for the animated README panel.
// Requires C++20 and Boost.Asio. Start a server on 127.0.0.1:9000
// to exercise the success path. This is a demonstration, not a benchmark.
#include <utility>
#include <boost/asio.hpp>
#include <algorithm>
#include <iostream>
#include <thread>
#include <vector>

// BEGIN ANIMATED EXCERPT
namespace net = boost::asio;
using tcp = net::ip::tcp;

int main() {
  net::io_context io;
  auto work = net::make_work_guard(io);
  tcp::socket socket(io);
  tcp::endpoint server(net::ip::make_address("127.0.0.1"), 9000);

  socket.async_connect(server, [&](auto ec) {
    std::cout << (ec ? ec.message() : "TCP connected") << '\n';
    boost::system::error_code ignored;
    socket.close(ignored);
    work.reset();
  });

  const auto n = std::clamp(
    std::thread::hardware_concurrency(), 1u, 4u);
  std::vector<std::jthread> workers;
  workers.reserve(n);
  for (unsigned i = 0; i < n; ++i)
    workers.emplace_back([&] { io.run(); });
}
// END ANIMATED EXCERPT
