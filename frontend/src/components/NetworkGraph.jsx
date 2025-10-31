import { useEffect, useRef, useState } from 'react';
import * as d3 from 'd3';

const NetworkGraph = ({ nodes, packets, threats }) => {
  const svgRef = useRef();
  const containerRef = useRef();
  const [dimensions, setDimensions] = useState({ width: 800, height: 600 });

  // Handle resize
  useEffect(() => {
    const updateDimensions = () => {
      if (containerRef.current) {
        const width = containerRef.current.offsetWidth;
        const height = Math.max(500, width * 0.6);
        setDimensions({ width, height });
      }
    };

    updateDimensions();
    window.addEventListener('resize', updateDimensions);
    return () => window.removeEventListener('resize', updateDimensions);
  }, []);

  useEffect(() => {
    if (!nodes || nodes.length === 0) return;

    const { width, height } = dimensions;

    // Clear previous SVG
    d3.select(svgRef.current).selectAll("*").remove();

    const svg = d3.select(svgRef.current)
      .attr('width', width)
      .attr('height', height)
      .style('background', '#0a0e27');

    // Create container for zoomable content
    const g = svg.append('g');

    // Create zoom behavior with better initial scale
    const zoom = d3.zoom()
      .scaleExtent([0.3, 3])
      .on('zoom', (event) => {
        g.attr('transform', event.transform);
      });

    svg.call(zoom);

    // Set initial zoom to fit all nodes
    const initialScale = 0.7;
    const initialTransform = d3.zoomIdentity
      .translate(width * 0.1, height * 0.1)
      .scale(initialScale);
    
    svg.call(zoom.transform, initialTransform);

    // Create force simulation with stronger forces for better spread
    const simulation = d3.forceSimulation(nodes)
      .force('charge', d3.forceManyBody().strength(-800)) // Stronger repulsion
      .force('center', d3.forceCenter(width / 2, height / 2))
      .force('collision', d3.forceCollide().radius(80)) // More spacing
      .force('x', d3.forceX(width / 2).strength(0.1))
      .force('y', d3.forceY(height / 2).strength(0.1));

    // Draw links (connections between nodes)
    const links = nodes.flatMap((source, i) =>
      nodes.slice(i + 1).map(target => ({ source, target }))
    );

    const link = g.selectAll('.link')
      .data(links)
      .enter()
      .append('line')
      .attr('class', 'link')
      .style('stroke', '#1e3a5f')
      .style('stroke-width', 2)
      .style('opacity', 0.4);

    // Draw nodes
    const node = g.selectAll('.node')
      .data(nodes)
      .enter()
      .append('g')
      .attr('class', 'node')
      .style('cursor', 'pointer')
      .call(d3.drag()
        .on('start', dragstarted)
        .on('drag', dragged)
        .on('end', dragended));

    // Node circles with glow effect
    node.append('circle')
      .attr('r', 30)
      .style('fill', d => {
        if (d.type === 'server') return '#00ff41';
        if (d.type === 'router') return '#00bfff';
        return '#ff6b35';
      })
      .style('stroke', '#fff')
      .style('stroke-width', 3)
      .style('filter', 'drop-shadow(0 0 8px currentColor)');

    // Node type icons
    node.append('text')
      .text(d => {
        if (d.type === 'server') return '🖥️';
        if (d.type === 'router') return '📡';
        return '💻';
      })
      .attr('text-anchor', 'middle')
      .attr('dy', 8)
      .style('font-size', '20px')
      .style('pointer-events', 'none');

    // Node labels
    node.append('text')
      .text(d => d.id.replace('_', ' ').toUpperCase())
      .attr('text-anchor', 'middle')
      .attr('dy', 50)
      .style('fill', '#fff')
      .style('font-size', '12px')
      .style('font-weight', 'bold')
      .style('text-shadow', '0 0 3px #000')
      .style('pointer-events', 'none');

    // IP labels
    node.append('text')
      .text(d => d.ip)
      .attr('text-anchor', 'middle')
      .attr('dy', 65)
      .style('fill', '#888')
      .style('font-size', '10px')
      .style('font-family', 'monospace')
      .style('pointer-events', 'none');

    // Drag functions
    function dragstarted(event, d) {
      if (!event.active) simulation.alphaTarget(0.3).restart();
      d.fx = d.x;
      d.fy = d.y;
    }

    function dragged(event, d) {
      d.fx = event.x;
      d.fy = event.y;
    }

    function dragended(event, d) {
      if (!event.active) simulation.alphaTarget(0);
      d.fx = null;
      d.fy = null;
    }

    // Update positions on simulation tick
    simulation.on('tick', () => {
      link
        .attr('x1', d => d.source.x)
        .attr('y1', d => d.source.y)
        .attr('x2', d => d.target.x)
        .attr('y2', d => d.target.y);

      node.attr('transform', d => `translate(${d.x},${d.y})`);
    });

    // Visualize packets
    if (packets && packets.length > 0) {
      const latestPacket = packets[packets.length - 1];
      const sourceNode = nodes.find(n => n.ip === latestPacket.source_ip);
      const destNode = nodes.find(n => n.ip === latestPacket.dest_ip);

      if (sourceNode && destNode) {
        const packet = g.append('circle')
          .attr('r', 6)
          .attr('cx', sourceNode.x)
          .attr('cy', sourceNode.y)
          .style('fill', latestPacket.is_malicious ? '#ff0000' : '#00ff41')
          .style('opacity', 1)
          .style('filter', 'drop-shadow(0 0 4px currentColor)');

        packet.transition()
          .duration(1000)
          .ease(d3.easeLinear)
          .attr('cx', destNode.x)
          .attr('cy', destNode.y)
          .style('opacity', 0)
          .remove();
      }
    }

    // Add zoom controls overlay
    const controls = svg.append('g')
      .attr('class', 'zoom-controls')
      .attr('transform', `translate(${width - 100}, ${height - 80})`);

    // Reset button
    const resetBtn = controls.append('g')
      .style('cursor', 'pointer')
      .on('click', () => {
        svg.transition()
          .duration(750)
          .call(zoom.transform, initialTransform);
      });

    resetBtn.append('rect')
      .attr('width', 90)
      .attr('height', 30)
      .attr('rx', 5)
      .style('fill', '#667eea')
      .style('opacity', 0.8);

    resetBtn.append('text')
      .attr('x', 45)
      .attr('y', 19)
      .attr('text-anchor', 'middle')
      .style('fill', '#fff')
      .style('font-size', '12px')
      .style('font-weight', 'bold')
      .style('pointer-events', 'none')
      .text('Reset View');

    // Instructions
    svg.append('text')
      .attr('x', 10)
      .attr('y', height - 10)
      .style('fill', '#666')
      .style('font-size', '11px')
      .text('🖱️ Scroll to zoom • Drag to pan • Drag nodes to move');

  }, [nodes, packets, threats, dimensions]);

  return (
    <div className="network-graph" ref={containerRef}>
      <h3>🌐 Network Topology</h3>
      <svg ref={svgRef}></svg>
    </div>
  );
};

export default NetworkGraph;