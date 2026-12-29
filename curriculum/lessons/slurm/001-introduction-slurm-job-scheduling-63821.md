# OSSlurm.001: Introduction to Slurm Job Scheduling

- Source: https://bitcoinversus.tech/2026/12/29/osslurm-001-introduction-slurm-job-scheduling/
- WordPress ID: 63821
- Difficulty: SuperFundamental (.001)
- Exact Gutenberg body: [001-introduction-slurm-job-scheduling-63821.html](001-introduction-slurm-job-scheduling-63821.html)


A high-performance computing (HPC) cluster combines multiple machines to process scientific simulations, data analysis and other demanding calculations. Several users may need the same processors and memory at once. Slurm is a workload manager that schedules requests according to shared resources and local policy. Rather than starting a lengthy simulation directly on a login server, a user submits a job to the scheduler.

## Learning objectives

By the end of this super-fundamental lesson, you will distinguish login nodes from compute nodes, define a job and a partition, request a small resource allocation, submit a batch script, interpret common queue states and cancel only your own example job when necessary.

Prerequisites: [Bash commands and paths](https://bitcoinversus.tech/2026/10/10/osbash-002-commands-paths-pwd-ls-cd-absolute-relative-paths-path/), [variables and quoting](https://bitcoinversus.tech/2026/10/15/osbash-003-variables-expansion-assignment-parameter-expansion-quoting-environment-command-substitution/), and a text editor. A real cluster requires an authorized account and site-specific Slurm configuration. Without access, the local shell exercise teaches the structure of the script.

## What Slurm manages

A **node** is a computing resource that may contain central processing units (CPUs), memory and other devices. A **login node** provides access for editing files and submitting jobs. A **compute node** executes scheduled work. A **partition** groups nodes and defines constraints such as time limits and eligible users. A **job** is a resource request for a specified interval; a **job step** is an execution within an allocation. The [SchedMD quick-start guide](https://slurm.schedmd.com/quickstart.html) explains these elements.

The scheduler considers resources, priority and restrictions. Submission does not imply immediate execution; jobs can remain pending until eligible resources are available. A task is a unit of parallel execution, while a CPU requested per task is a processor resource for that task. Request only what the program needs.

HPC2N’s [introduction to the Slurm batch scheduler](https://www.youtube.com/watch?v=GA3xZ-eG6yk) covers common commands and resource allocation.

<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=GA3xZ-eG6yk
</div><figcaption class="wp-element-caption"><em>HPC2N presents a structured introduction to Slurm in the NAISS training course on running jobs on HPC systems. It explains scheduling and common user commands. The demonstrations use a training environment; available partitions and limits differ by cluster.</em></figcaption></figure>

<figure class="wp-block-image size-full"><img src="https://bitcoinversus.tech/wp-content/uploads/2026/12/osslurm-001-body-20261229.webp" alt="Server racks in the NOIRLab Headquarters computer server room" class="wp-image-63819"/><figcaption class="wp-element-caption"><em>Server racks at NOIRLab headquarters in Tucson illustrate the physical machines behind shared scientific computing. A scheduler manages logical requests against available hardware according to site policies. The photograph does not establish that the photographed machines run Slurm. Photo: NOIRLab/NSF/AURA/T. Slovinský, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:NOIRLab_HQ_Server_Racks_(6V6A0395-CC).jpg), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); resized and watermarked.</em></figcaption></figure>

## A first batch script

A **batch script** is a file containing shell commands and optional resource requests. Save the following lines in `hello.slurm`. The `#SBATCH` directives are interpreted by Slurm during submission; Bash treats them as comments. The example requests one task, one CPU per task, two minutes of elapsed running time and 128 mebibytes (MiB) of memory; your site may require a specific account, partition or minimum allocation. See the [sbatch reference](https://slurm.schedmd.com/sbatch.html).

`#!/bin/bash`

`#SBATCH --job-name=hello-slurm`

`#SBATCH --ntasks=1`

`#SBATCH --cpus-per-task=1`

`#SBATCH --time=00:02:00`

`#SBATCH --mem=128M`

`#SBATCH --output=hello-%j.out`

`printf 'hello from the payload\n'`

`printf 'requested work: one task\n'`

The `--output` directive specifies the output filename. Slurm replaces `%j` with the assigned job ID. `printf` writes the two lines to standard output. For output streams, see [Bash redirection](https://bitcoinversus.tech/2026/12/18/osbash-019-bash-redirection-stdout-stderr-descriptor-order/).

Local exercise: check syntax and run only the Bash payload. The `-n` flag checks shell syntax without executing the script. Bash ignores resource requests when run directly and does not submit a Slurm job.

`bash -n hello.slurm`

`bash hello.slurm`

The local check with GNU Bash 5.2.37 on Linux returned exit status 0 and printed two lines:

`hello from the payload`

`requested work: one task`

No Slurm client was installed in the test environment. The following cluster operations and resulting queue or filename behavior are expectations from SchedMD documentation, not a live cluster test.

## Submit and monitor a real job

On an authorized training cluster, submit the file from your working directory. The `sbatch` command sends a batch request to Slurm. A successful response normally includes a numerical job ID; it does not establish that the payload has run.

`sbatch hello.slurm`

Use `squeue` to display jobs. The `--me` option limits the listing to your jobs. A pending job (`PD` in the default short state column) awaits scheduling; a running job (`R`) is actively using an allocation. A completed job may disappear from the active queue before you query it.

`squeue --me`

The `sacct` command reports accounting information where the site enables accounting. Replace `12345` with your actual job ID; the number is illustrative only.

`sacct -j 12345 --format=JobID,State,Elapsed`

After successful completion the file would be named `hello-12345.out` if the illustrative ID really were 12345. Inspect the actual output file using your own job ID. A `COMPLETED` state indicates successful job completion; always verify program output. Review [Bash pipelines and error handling](https://bitcoinversus.tech/2026/11/29/osbash-008-bash-pipelines-pipefail-pipestatus-reliable-error-handling/) for exit status.

The [CÉCI and CISM HPC workload-manager training](https://www.youtube.com/watch?v=QBQmrkVjDE4) demonstrates submission scripts and monitoring.

<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=QBQmrkVjDE4
</div><figcaption class="wp-element-caption"><em>CÉCI and CISM HPC provide a practical session on preparing scripts, requesting resources and monitoring jobs. The session also introduces advanced parallel workloads. Follow your own cluster policies rather than copying site-specific partition names.</em></figcaption></figure>

A [community discussion in r/HPC](https://www.reddit.com/r/HPC/comments/1fabcyj/) illustrates the distinction between submitting a batch script and launching steps inside an allocation. The SchedMD manuals are authoritative for command behavior.

<figure class="wp-block-embed is-type-rich is-provider-reddit wp-block-embed-reddit"><div class="wp-block-embed__wrapper">
https://www.reddit.com/r/HPC/comments/1fabcyj/
</div><figcaption class="wp-element-caption"><em>A beginner asks how srun and salloc relate in HPC workflows. Responses discuss the separation between submission and execution. The thread reinforces a common conceptual question; verify site-specific advice against cluster documentation.</em></figcaption></figure>

## Safety and troubleshooting

Do not run prolonged workloads on login nodes or submit work to another person's account. Check the site guide before changing memory, time, account or partition settings. If the queue reports a pending reason, read it before changing the script. If the job fails, inspect output, accounting state and exit status; do not repeatedly resubmit a failing job.

To cancel only your own pending or running example, replace the illustrative ID with the actual ID returned by submission. Verify the job belongs to you before canceling. The [scancel reference](https://slurm.schedmd.com/scancel.html) explains cancellation and authorization.

`scancel 12345`

The [BYU Supercomputing introduction to Slurm tools](https://www.youtube.com/watch?v=U42qlYkzP9k) demonstrates submission, queue inspection and cancellation.

<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=U42qlYkzP9k
</div><figcaption class="wp-element-caption"><em>BYU Supercomputing demonstrates basic Slurm commands for submitting, monitoring and canceling jobs. The video predates current releases, so consult current command references for flags. The central concepts of job identifiers and targeted cancellation remain useful.</em></figcaption></figure>

## Practice exercises and worked answers

**1. Why avoid running a lengthy simulation on a login node?**

**Answer:** A login node is a shared access machine used for file management and submission; a compute node executes allocated workloads. Using Slurm to request compute nodes protects interactive access and respects scheduling policy.

**2. What does a partition represent?**

**Answer:** A partition is a logical grouping of compute nodes with scheduling limits and access rules. It can contain multiple nodes and may overlap other partitions; it is not necessarily one physical server.

**3. How many CPUs does a job with two tasks and three CPUs per task request?**

**Answer:** A task is a unit of execution; a CPU per task is a processor resource assigned to each task. Multiplying 2 tasks × 3 CPUs/task gives 6 CPU resources. The request does not prove the program uses all six.

**4. What does PD mean in squeue?**

**Answer:** squeue is Slurm's queue-display command. PD stands for pending: the scheduler has not started the job. Availability, priority and partition constraints can delay execution; submission does not guarantee immediate start.

**5. Does running bash hello.slurm locally validate the allocation?**

**Answer:** Bash is a command interpreter; it treats #SBATCH lines as comments. Local execution verifies only the shell payload. sbatch is Slurm's batch-submission utility and requests actual scheduler-managed resources.

## Next steps

The next lesson covers partitions, node states and resource selection with [sinfo](https://slurm.schedmd.com/sinfo.html). Review the [squeue documentation](https://slurm.schedmd.com/squeue.html) and [sacct reference](https://slurm.schedmd.com/sacct.html) before using an authorized cluster.

<em>Featured image: original AI-generated editorial illustration of a computing environment, not an actual Slurm installation.</em>

