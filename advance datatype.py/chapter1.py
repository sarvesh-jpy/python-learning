import arrow 

brewing_time = arrow.utcnow()
brewing_time.to('US/Pacific')

from collections import namedtuple
chaiprofile = namedtuple('Chaiprofile', ['name', 'spiciness', 'sweetness', 'milkiness'])