"""Example to Register Device into All NMS."""

from nautobot.apps.jobs import Job, ObjectVar, register_jobs
from nautobot.dcim.models import Device


class DeviceRegistration(Job):
    """Simple Job to Execute Show Command."""

    device = ObjectVar(model=Device, required=False)

    class Meta:
        """Meta object boilerplate for device registration."""

        name = "Device Register."
        description = "Register all devices in NMS."
        has_sensitive_variables = False
        hidden = False

    def run(self, *args, **kwargs):  # pragma: no cover
        """Process device registration job."""
        self.logger.debug("Starting Device Registration for %s.", self.device.name)


jobs = [DeviceRegistration]

register_jobs(*jobs)
