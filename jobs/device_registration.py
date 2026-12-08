"""Example to Register Device into All NMS."""

from nautobot.apps.jobs import BooleanVar, Job, MultiObjectVar, register_jobs
from nautobot.dcim.models import Device


class DeviceRegistration(Job):
    """Simple Job to Execute Show Command."""

    devices = MultiObjectVar(model=Device, required=False)
    debug = BooleanVar(description="Enable for more verbose debug logging")

    class Meta:
        """Meta object boilerplate for device registration."""

        name = "Device Register."
        description = "Register all devices in NMS."
        has_sensitive_variables = False
        hidden = True

    def run(self, *args, **kwargs):  # pragma: no cover
        """Process device registration job."""
        self.debug("Starting Device Registration for %s.", kwargs["devices"])


jobs = [DeviceRegistration]

register_jobs(*jobs)
