"""Wind triangle and drift simulation for drone flight legs."""
import math

def wind_triangle(course_deg, airspeed, wind_from_deg, wind_speed):
    # Vector: ground = air + wind (wind blows FROM wind_from)
    wind_to=math.radians(wind_from_deg+180)
    wx,wy=wind_speed*math.sin(wind_to),wind_speed*math.cos(wind_to)
    cx,cy=math.sin(math.radians(course_deg)),math.cos(math.radians(course_deg))
    # Solve heading so ground track follows course
    cross=wx*cy-wy*cx  # wind component perpendicular to course
    along=wx*cx+wy*cy
    if abs(cross)>=airspeed: return None
    crab=math.degrees(math.asin(cross/airspeed))
    heading=(course_deg-crab)%360
    ground=math.sqrt(airspeed**2-cross**2)+along
    return heading,crab,ground

def main():
    print("DroneLab Wind Drift Simulator"); print("="*64)
    wind_from,wind_speed,airspeed=270,6.0,12.0
    print(f"Wind from {wind_from}° at {wind_speed} m/s, airspeed {airspeed} m/s\n")
    total=0
    for course,dist in [(0,800),(90,1200),(180,800),(270,1200)]:
        r=wind_triangle(course,airspeed,wind_from,wind_speed)
        heading,crab,ground=r; t=dist/ground; total+=t
        print(f"Course {course:>3}° {dist:>4} m -> heading {heading:5.1f}° crab {crab:+5.1f}° "
              f"ground {ground:4.1f} m/s time {t:5.0f} s")
    print(f"\nTotal route time: {total/60:.1f} min (calm: {4000/airspeed/60:.1f} min)")
    print("\nUncorrected drift in 60 s (heading = course):")
    for ws in (2,4,6,8,10):
        print(f"  wind {ws:>2} m/s -> drift up to {ws*60:>3} m/min crosswind")
    print(f"\nMax safe steady wind at 60% airspeed rule: {airspeed*0.6:.1f} m/s")

if __name__ == "__main__":
    main()
