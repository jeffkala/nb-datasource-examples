"""Module for design jobs."""

from nautobot.apps.jobs import register_jobs

try:
  from nautobot_design_builder.util import load_jobs
  load_jobs("jobs")
except:
  pass

from .tcp_connectivity_check import ConnectivityCheckTask
from .command_getter import CommandExecution
# from .debug_nornir_inventory import DebugInventoryJob

# register_jobs(ConnectivityCheckTask, CommandExecution, DebugInventoryJob)
register_jobs(ConnectivityCheckTask, CommandExecution)
