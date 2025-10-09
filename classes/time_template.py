from classes.support_functions import *
from datetime import datetime, timedelta


class MyTime(object):
	def __init__(self, sec_time=0, min_time=0, hour_time=0, day_time=0):
		"""
		Initialize MyTime with days, hours, minutes, and seconds.
		"""
		self.days = day_time
		self.hours = hour_time
		self.minutes = min_time
		self.seconds = sec_time

	@classmethod
	def from_datetime(cls, dt: datetime):
		"""
		Create MyTime from a datetime object.
		"""
		return cls(
			sec_time=int(round(dt.second + dt.microsecond / 1e6,2)),
			min_time=dt.minute,
			hour_time=dt.hour,
			day_time=dt.day
		)

	@classmethod
	def from_timedelta(cls, td: timedelta):
		"""
		Create MyTime from a timedelta object.
		"""
		total_seconds = int(td.total_seconds())
		days = td.days
		hours, remainder = divmod(total_seconds, 3600)
		hours = hours % 24
		minutes, seconds = divmod(remainder, 60)
		return cls(sec_time=seconds, min_time=minutes, hour_time=hours, day_time=days)

	def greater_than(self, other):
		if not isinstance(other, MyTime):
			raise ValueError("Unsupported type for comparison")
		return self.convert_time_in_seconds() > other.convert_time_in_seconds()




	def to_timedelta(self):
		"""
		Convert MyTime to a timedelta object.
		"""
		return timedelta(days=self.days, hours=self.hours, minutes=self.minutes, seconds=self.seconds)

	def to_datetime(self, base_date=None):
		"""
		Convert MyTime to a datetime object, using base_date if provided.
		"""
		if base_date is None:
			base_date = datetime.today().replace(hour=0, minute=0, second=0, microsecond=0)
		return base_date + self.to_timedelta()

	def set_time(self, days=0, hours=0, minutes=0, seconds=0):
		"""
		Set the time values.
		"""
		self.days = days
		self.hours = hours
		self.minutes = minutes
		self.seconds = seconds

	def add(self, other):
		"""
		Add another MyTime or timedelta to this time.
		"""
		if isinstance(other, MyTime):
			td = self.to_timedelta() + other.to_timedelta()
		elif isinstance(other, timedelta):
			td = self.to_timedelta() + other
		else:
			raise ValueError("Unsupported type for addition")
		result = MyTime.from_timedelta(td)
		self.days, self.hours, self.minutes, self.seconds = result.days, result.hours, result.minutes, result.seconds

	def __str__(self):
		return f"{self.hours:02d}:{self.minutes:02d}:{self.seconds:06.3f}"


	def to_string(self):
		return f"{self.days:02d}:{self.hours:02d}:{self.minutes:02d}:{self.seconds:06.3f}"

	def convert_time_in_seconds(self):
		return (
			self.seconds
			+ self.minutes * 60
			+ self.hours * 3600
			+ self.days * 86400
		)