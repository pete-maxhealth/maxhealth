"""Mocked Open-Meteo forecast for the weather video: a tongue-in-cheek UK week, one per season.
The week is deliberately extreme (as near to a real UK weekly range as you can get) with two or three ordinary days mixed in.
Use: body = week('winter')  -> JSON for api.open-meteo.com/v1/forecast; SEASONS has the date, place and the fixed clock to use.
Sunrise and sunset are NOT in the forecast: the app works them out from the location and the date, so set the page clock to SEASONS[s]['date']."""
import math
# season -> (ISO date of day 0, place, lat, lon, peak UV allowed, [8 days of (label, code, tmin, tmax, rain%, uv, wind mph, gust mph)])
SEASONS = {
 'spring': {'date': '2027-04-12', 'name': 'London', 'lat': 51.51, 'lon': -0.13, 'days': [
   ('Ordinary spring day', 2, 7, 15, 20, 4, 8, 14), ('Sun, then hail', 80, 4, 12, 70, 3, 16, 30), ('Sudden summer', 0, 10, 25, 5, 6, 6, 10),
   ('Gale', 3, 6, 11, 40, 2, 32, 52), ('Frost on the cars', 0, -1, 8, 5, 4, 5, 9), ('Ordinary spring day', 2, 6, 14, 25, 4, 9, 16),
   ('Drizzle, all day', 51, 8, 12, 80, 1, 10, 17), ('Ordinary spring day', 1, 7, 16, 15, 5, 7, 12)]},
 'summer': {'date': '2027-07-12', 'name': 'London', 'lat': 51.51, 'lon': -0.13, 'days': [
   ('Ordinary summer day', 2, 14, 22, 20, 6, 8, 14), ('Heatwave', 0, 20, 34, 0, 9, 5, 8), ('Thunderstorms', 95, 17, 24, 90, 4, 18, 38),
   ('Ordinary summer day', 1, 13, 21, 15, 6, 9, 15), ('Cold, wet, in July', 63, 11, 15, 90, 2, 17, 30), ('Hot again', 0, 18, 31, 5, 8, 6, 10),
   ('Ordinary summer day', 2, 14, 23, 25, 6, 8, 14), ('Humid and grey', 3, 16, 24, 40, 3, 7, 12)]},
 'autumn': {'date': '2027-10-11', 'name': 'London', 'lat': 51.51, 'lon': -0.13, 'days': [
   ('Ordinary autumn day', 3, 8, 14, 35, 2, 10, 17), ('Fog', 45, 7, 11, 10, 1, 3, 5), ('Named storm', 65, 9, 14, 95, 1, 38, 62),
   ('Bright and crisp', 0, 3, 13, 5, 3, 7, 12), ('Ordinary autumn day', 2, 7, 13, 30, 2, 9, 15), ('Indian summer', 0, 11, 22, 5, 4, 5, 9),
   ('Sideways rain', 63, 9, 12, 90, 1, 24, 40), ('Ordinary autumn day', 3, 8, 14, 30, 2, 10, 16)]},
 'winter': {'date': '2027-01-18', 'name': 'London', 'lat': 51.51, 'lon': -0.13, 'days': [
   ('Ordinary winter day', 3, 2, 7, 30, 1, 10, 16), ('Snow', 73, -3, 1, 80, 1, 12, 22), ('Ice rink pavements', 0, -6, 0, 5, 2, 4, 7),
   ('Sudden mild', 3, 8, 13, 40, 1, 14, 24), ('Storm', 65, 7, 11, 90, 1, 36, 58), ('Ordinary winter day', 2, 1, 6, 20, 1, 9, 15),
   ('Grey, damp, nothing', 3, 3, 6, 50, 0, 7, 12), ('Ordinary winter day', 3, 2, 7, 30, 1, 10, 16)]},
}
def week(season):
    s = SEASONS[season]; y, m, d = map(int, s['date'].split('-'))
    import datetime; start = datetime.date(y, m, d); times = []; T = []; A = []; C = []; R = []; U = []; W = []; G = []
    D = {k: [] for k in ('time', 'apparent_temperature_max', 'temperature_2m_max', 'temperature_2m_min', 'uv_index_max', 'precipitation_probability_max', 'weather_code', 'wind_speed_10m_max', 'wind_gusts_10m_max')}
    for i, (label, code, tmin, tmax, rain, uv, wind, gust) in enumerate(s['days']):
        day = start + datetime.timedelta(days=i); chill = wind * 0.25
        D['time'].append(day.isoformat()); D['temperature_2m_max'].append(tmax); D['temperature_2m_min'].append(tmin); D['apparent_temperature_max'].append(round(tmax - chill, 1))
        D['uv_index_max'].append(uv); D['precipitation_probability_max'].append(rain); D['weather_code'].append(code); D['wind_speed_10m_max'].append(wind); D['wind_gusts_10m_max'].append(gust)
        for h in range(24):
            t = tmin + (tmax - tmin) * (0.5 - 0.5 * math.cos((h - 3) / 24 * 2 * math.pi)) if True else 0
            times.append(f'{day.isoformat()}T{h:02d}:00'); T.append(round(t, 1)); A.append(round(t - chill, 1)); C.append(code)
            R.append(rain); U.append(round(uv * max(0, math.sin((h - 6) / 12 * math.pi)), 1) if 6 <= h <= 18 else 0); W.append(wind); G.append(gust)
    now = T[8]
    return {'current': {'temperature_2m': now, 'apparent_temperature': A[8], 'weather_code': C[8]}, 'daily': D,
            'hourly': {'time': times, 'temperature_2m': T, 'apparent_temperature': A, 'weather_code': C, 'precipitation_probability': R, 'uv_index': U, 'wind_speed_10m': W, 'wind_gusts_10m': G}}
if __name__ == '__main__':
    import json, sys; print(json.dumps(week(sys.argv[1] if len(sys.argv) > 1 else 'winter'))[:300])
