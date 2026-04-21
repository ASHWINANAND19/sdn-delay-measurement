from mininet.net import Mininet
from mininet.node import RemoteController, OVSSwitch
from mininet.cli import CLI
from mininet.log import setLogLevel
from mininet.link import TCLink

def create_topology():
	net = Mininet(controller=RemoteController,
			switch=OVSSwitch,
			link=TCLink)
	c0 = net.addController('c0', ip='127.0.0.1', port=6653)
	
	s1 = net.addSwitch('s1', failMode='secure')
	s2 = net.addSwitch('s2', failMode='secure')
	s3 = net.addSwitch('s3', failMode='secure')
	
	h1 = net.addHost('h1', ip='10.0.0.1')
	h2 = net.addHost('h2', ip='10.0.0.2')
	h3 = net.addHost('h3', ip='10.0.0.3')
	
	net.addLink(h1, s1)
	net.addLink(h2, s2)
	net.addLink(h3, s3)
	net.addLink(s1, s2, delay='5ms')   # path 1
	net.addLink(s2, s3, delay='15ms')  # path 2
	net.start()
	CLI(net)
	net.stop()
	
if __name__ == '__main__':
	setLogLevel('info')
	create_topology()
