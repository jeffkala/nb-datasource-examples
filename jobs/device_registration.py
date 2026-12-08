"""Example to Register Device into All NMS."""

from nautobot.apps.jobs import Job, JobHookReceiver, ObjectVar, register_jobs
from nautobot.dcim.models import Device
from nautobot.extras.choices import ObjectChangeActionChoices


class DeviceRegistration(Job):
    """Simple Job to Register Devices in NMS."""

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


class DeviceRegistrationReceiver(JobHookReceiver):
    """Simple Job to Register Devices in NMS."""

    device = ObjectVar(model=Device, required=False)

    class Meta:
        """Meta object boilerplate for device registration."""

        name = "Device Register Job Hook"
        description = "Register all devices in NMS."
        has_sensitive_variables = False
        hidden = False

    def receive_job_hook(self, change, action, changed_object):
        """Job Hook Code"""
        self.logger.info("Change: %s", change)
        self.logger.info("Action: %s", action)
        self.logger.info("changed_object: %s", changed_object)

        if action == ObjectChangeActionChoices.ACTION_DELETE:
            self.logger.info("Object was deleted, the device needs to be unregistered")
        snapshots = change.get_snapshots()
        self.logger.info("DIFF: %s", snapshots["differences"])

    def validate_device(self, device):
        # add business logic to validate serial
        return True


jobs = [DeviceRegistration, DeviceRegistrationReceiver]

register_jobs(*jobs)
