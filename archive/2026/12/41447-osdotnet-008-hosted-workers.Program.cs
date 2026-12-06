using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;

var builder = Host.CreateApplicationBuilder(args);
builder.Services.AddHostedService<ProbeWorker>();
using var host = builder.Build();
await host.RunAsync();

sealed class ProbeWorker(ILogger<ProbeWorker> log) : BackgroundService
{
    protected override async Task ExecuteAsync(CancellationToken stoppingToken)
    {
        log.LogInformation("Worker started");
        try
        {
            while (!stoppingToken.IsCancellationRequested)
            {
                log.LogInformation("Heartbeat");
                await Task.Delay(TimeSpan.FromSeconds(1), stoppingToken);
            }
        }
        catch (OperationCanceledException) when (stoppingToken.IsCancellationRequested)
        {
            // Expected cooperative shutdown.
        }
        finally
        {
            log.LogInformation("Worker cleanup");
        }
    }
}
