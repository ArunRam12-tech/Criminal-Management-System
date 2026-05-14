from graphviz import Digraph

# Initialize the Digraph object
dot = Digraph(comment='Prisoner Management System')

# Add nodes for the main components
dot.node('A', 'Start')
dot.node('B', 'Initialize Window and Frames')
dot.node('C', 'Create Input Fields')
dot.node('D', 'Add Buttons')
dot.node('E', 'Database Operations')
dot.node('F', 'Run Main Loop')
dot.node('G', 'End')

# Add edges to represent the flow
dot.edges(['AB', 'BC', 'CD', 'DE', 'EF', 'FG'])

# Database operations subgraph
with dot.subgraph(name='cluster_db') as c:
    c.attr(style='filled', color='lightgrey')
    c.node_attr.update(style='filled', color='white')
    c.node('EA', 'Insert')
    c.node('EB', 'Update')
    c.node('EC', 'Delete')
    c.node('ED', 'Fetch')
    c.node('EE', 'Search')
    c.edge('E', 'EA')
    c.edge('E', 'EB')
    c.edge('E', 'EC')
    c.edge('E', 'ED')
    c.edge('E', 'EE')
    c.attr(label='Database Operations')

# Render the flowchart
flowchart_path = 'prisoner_management_system_flowchart'
dot.render(flowchart_path, format='png')
