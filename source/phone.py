"""Illustrative local search in the home page hero. No external map or geolocation."""
from partials import ICONS


def _street_map():
    return """
<svg class="phone-map" viewBox="0 0 300 262" preserveAspectRatio="xMidYMid slice">
  <rect width="300" height="262" fill="#e5ebf0"/>
  <path fill="#c2e5c9" d="M0 47L51 33L62 82L48 120L0 127ZM225 60L279 76L262 122L210 110ZM86 238L95 204L145 200L161 235L140 262H60Z"/>
  <path fill="#b6debc" d="M187 210Q223 175 273 185L320 219V263H168Z"/>
  <path d="M-10 258C63 172 85 282 170 223S260 230 311 176" fill="none" stroke="#9ecff3" stroke-width="15"/>
  <g fill="none" stroke="white" stroke-width="3" stroke-linejoin="round">
    <path d="M12 55L43 215M37 61L67 214M61 59L93 224M92 56L115 202M117 62L132 148M137 61L145 122L155 153M166 55L173 109L195 202M188 65L210 146L220 192M221 66L202 142M247 68L218 161L232 191M277 83L251 159L260 205M305 96L277 163L291 201"/>
    <path d="M-5 103L95 85L165 80M-10 126L177 97L313 138M-5 147L153 120L300 159M-10 183L77 167L110 158M-5 209L92 188L177 180L303 173M17 218L63 205L114 202M235 234L312 202M251 260L310 232M258 218L281 263M288 211L307 243"/>
    <g stroke="#c8d3db" stroke-width="9">
      <path id="phone-roads" d="M-5 165L102 145Q112 143 127 145L307 165M144 -5L180 177L208 273M-12 87L113 68L179 74L310 114"/>
    </g>
    <use href="#phone-roads" stroke-width="7"/>
    <path d="M-12 87L113 68L179 74L310 114" stroke="#f9dc97" stroke-width="5"/>
  </g>
  <g fill="#667a8e" font-size="9" font-weight="500" text-anchor="middle">
    <text x="43" y="152" transform="rotate(-11 43 152)">W Main St</text>
    <text x="231" y="152" transform="rotate(7 231 152)">E Main St</text>
    <text x="144" y="183" fill="#43566a" font-size="14" font-weight="600" stroke="#fff" stroke-width="3" paint-order="stroke">Somerville</text>
  </g>
  <g fill="#7892ac" stroke="white" stroke-width="1.5">
    <path id="phone-pin" d="M0 0C-2-3-9-9-9-15A9 9 0 1 1 9-15C9-9 2-3 0 0Z" transform="translate(65 135)"/>
    <use href="#phone-pin" x="161" y="-5"/>
    <use href="#phone-pin" x="18" y="73"/>
  </g>
  <g transform="translate(144 158)">
    <circle class="phone-pulse" r="22" fill="#2c70db"/>
    <g class="phone-pin">
      <path d="M0 1C-3-4-16-15-16-25A16 16 0 1 1 16-25C16-15 3-4 0 1Z" fill="currentColor" stroke="white" stroke-width="2"/>
      <circle cy="-25" r="6" fill="white"/>
    </g>
  </g>
  <g transform="translate(201 176)" fill="#397cf4">
    <circle r="20" opacity=".15"/>
    <circle r="6" stroke="white" stroke-width="2"/>
  </g>
</svg>"""


def phone_mock():
    listings = [
        ("Your business", "Somerville"),
        ("Plumbing &amp; Heating", "Raritan"),
        ("Drain Services", "Bridgewater"),
        ("Plumbing Repair", "Somerville"),
    ]
    results = "".join(f"""
        <li{' class="you"' if i == 0 else ''}>
          <div><b>{name}</b><span>Plumber · {town}, NJ</span></div>
          <i>{ICONS['phone']}</i>
        </li>""" for i, (name, town) in enumerate(listings))
    return f"""
<div class="phone" data-animate aria-hidden="true">
  <span class="phone-keys"></span>
  <div class="phone-screen">
    <div class="phone-view">
      {_street_map()}
      <div class="phone-status">
        <span>9:41</span><i></i>
        <svg viewBox="0 0 64 14" fill="currentColor">
          <path d="M0 12V9h3v3zm4 0V7h3v5zm4 0V5h3v7zm4 0V2h3v10z"/>
          <path d="M21 5Q28-1 35 5M23.5 8Q28 4 32.5 8M26 11Q28 9 30 11" fill="none" stroke="currentColor" stroke-width="2.2"/>
          <rect x="41" y="2" width="20" height="10" rx="3" stroke="currentColor" stroke-opacity=".55" fill="none"/>
          <rect x="43" y="4" width="15" height="6" rx="1.3"/><path d="M63 5Q65 7 63 9Z"/>
        </svg>
      </div>
      <div class="srch">
        {ICONS['search']}<span class="srch-q">emergency plumber near me</span>
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round">
          <rect x="9" y="3" width="6" height="12" rx="3" fill="currentColor" stroke="none"/>
          <path d="M6 11v1a6 6 0 0 0 12 0v-1M12 18v3"/>
        </svg>
      </div>
    </div>
    <div class="phone-sheet">
      <div class="phone-heading">Nearby plumbers <span>Sample results</span></div>
      <ol class="plist">{results}
      </ol>
    </div>
  </div>
</div>"""
