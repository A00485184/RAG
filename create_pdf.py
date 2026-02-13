
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

def create_sample_pdf(filepath):
    c = canvas.Canvas(filepath, pagesize=letter)
    width, height = letter
    
    # Title
    c.setFont("Helvetica-Bold", 16)
    c.drawString(72, height - 72, "Nova Scotia Driver's Handbook - Chapter 2 (Excerpt)")
    
    # Content body
    c.setFont("Helvetica", 12)
    y_position = height - 100
    line_height = 14
    
    text = """
    Crosswalk Guards:
    Crosswalk guards are appointed and employed to direct children crossing highways to or from school. 
    Drivers are required to obey their signals, typically a stop sign (paddle) held facing the vehicle. 
    Failure to comply can result in demerit points on a driver's record. Guards should stand back from 
    the curb and ensure all traffic has stopped before allowing students to cross.

    Green Signal:
    A green signal light indicates that, when safe, drivers may proceed unless otherwise directed by a 
    traffic sign or peace officer. Drivers must yield the right of way to pedestrians in the crosswalk, 
    including those using wheelchairs, and to other vehicles already in the intersection or approaching 
    closely enough to pose an immediate hazard. When turning left on a green signal, drivers must yield 
    to oncoming vehicles and any pedestrians in their path.
    A green arrow means you can turn in the direction of the arrow and proceed through the intersection.
    Flashing Green Signal: A flashing green signal means that facing traffic may turn left, go straight 
    ahead, or turn right.
    
    Emergency Vehicles:
    Drivers of emergency vehicles (such as police cars, ambulances, and fire department vehicles) with 
    flashing lights and sirens have the right of way. When an emergency vehicle approaches from ahead 
    or behind, drivers must move to the right edge or curb of the road and stop completely, remaining 
    stopped until the emergency vehicle has passed or a peace officer directs them to move.
    Nova Scotia's "Move Over" law requires drivers to slow down and move over when approaching a stopped 
    emergency vehicle with flashing lights. Drivers must slow down to 60 km/h or the posted speed limit 
    if it is lower than 60 km/h.
    """
    
    for line in text.split('\n'):
        if y_position < 72:
            c.showPage()
            c.setFont("Helvetica", 12)
            y_position = height - 72
        c.drawString(72, y_position, line.strip())
        y_position -= line_height
        
    c.save()

if __name__ == "__main__":
    create_sample_pdf("data/DH-Chapter2.pdf")
    print("Created sample PDF at data/DH-Chapter2.pdf")
