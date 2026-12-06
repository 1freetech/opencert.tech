const std = @import("std");
const PortError = error{InvalidPort};

fn port(n: u32) PortError!u16 {
    if (n == 0 or n > 65535) return error.InvalidPort;
    return @intCast(n);
}
fn checkedPort(n: u32) PortError!u16 {
    return try port(n);
}
fn defaultPort(n: u32) u16 {
    return port(n) catch 443;
}
fn reserve(n: u32, active: *bool) PortError!u16 {
    active.* = true;
    errdefer active.* = false;
    return try port(n);
}
test "valid port" {
    try std.testing.expectEqual(@as(u16, 8080), try checkedPort(8080));
}
test "invalid port propagates" {
    try std.testing.expectError(error.InvalidPort, checkedPort(0));
    try std.testing.expectError(error.InvalidPort, checkedPort(65536));
}
test "fallback" {
    try std.testing.expectEqual(@as(u16, 443), defaultPort(0));
}
test "errdefer rolls back on failure only" {
    var active = false;
    try std.testing.expectError(error.InvalidPort, reserve(0, &active));
    try std.testing.expect(!active);
    _ = try reserve(8080, &active);
    try std.testing.expect(active);
}
