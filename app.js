// JavaScript for De stridbara svenskarna Dashboard
// DETTA ÄR EN PROTOTYP - INTE VERKLIG DATA

// Global variables
let map;
let markers = [];
let filteredEvents = [];
let db; // SQLite database instance

// Initialize the application
document.addEventListener('DOMContentLoaded', async function () {
    console.log('DOM Content Loaded - Starting initialization');

    // Add a timeout to detect if loading is hanging
    const timeoutId = setTimeout(() => {
        console.error('TIMEOUT: Loading took more than 30 seconds!');
        const overlay = document.getElementById('loading-overlay');
        if (overlay && overlay.style.display !== 'none') {
            overlay.innerHTML = `
                <div style="text-align: center; color: #ff9800; padding: 20px;">
                    <h2>Laddningen tar längre tid än förväntat</h2>
                    <p>Detta kan bero på en långsam nätverksanslutning eller ett problem med databasen.</p>
                    <p style="font-size: 14px; color: #666;">Kontrollera konsolen (F12) för felsökningsinformation.</p>
                    <button onclick="location.reload()" style="margin-top: 20px; padding: 10px 20px; cursor: pointer;">Försök igen</button>
                </div>
            `;
        }
    }, 30000); // 30 second timeout

    try {
        showDisclaimer();
        console.log('Disclaimer shown');

        initializeMap();
        console.log('Map initialized');

        setupEventListeners();
        console.log('Event listeners set up');

        // Properly await the async data loading
        await loadAndProcessData();
        console.log('Data loading complete');

        // Clear timeout if we finished successfully
        clearTimeout(timeoutId);
    } catch (error) {
        clearTimeout(timeoutId);
        console.error('Error during initialization:', error);
        const overlay = document.getElementById('loading-overlay');
        if (overlay) {
            overlay.innerHTML = `
                <div style="text-align: center; color: #e74c3c; padding: 20px;">
                    <h2>Initialiseringsfel</h2>
                    <p style="margin: 10px 0; font-weight: bold;">${error.message}</p>
                    <p style="font-size: 14px; color: #666;">Se konsolen för mer detaljer.</p>
                    <button onclick="location.reload()" style="margin-top: 20px; padding: 10px 20px; cursor: pointer;">Ladda om sidan</button>
                </div>
            `;
        }
    }
});

// Show prominent disclaimer banner
function showDisclaimer() {
    const disclaimer = document.createElement('div');
    disclaimer.style.cssText = `
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        background-color: #ff6b6b;
        color: white;
        padding: 15px;
        text-align: center;
        font-weight: bold;
        font-size: 16px;
        z-index: 10000;
        box-shadow: 0 2px 8px rgba(0,0,0,0.3);
    `;
    disclaimer.innerHTML = '⚠️ VARNING: Detta är en prototype för "De stridbara svenskarna" - INTE verklig historisk data ⚠️';
    document.body.insertBefore(disclaimer, document.body.firstChild);

    // Adjust body padding to account for fixed banner
    document.body.style.paddingTop = '60px';
}

// Initialize the map
function initializeMap() {
    // Create a simple map centered on Sweden
    map = L.map('map').setView([60.1282, 18.6435], 5);

    // Add OpenStreetMap tiles
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
    }).addTo(map);
}

// Set up event listeners for filters
function setupEventListeners() {
    document.getElementById('apply-filters').addEventListener('click', applyFilters);

    // Initialize date inputs with default values for historical period (1820-1940)
    // Note: HTML date inputs use YYYY-MM-DD format
    document.getElementById('start-date').value = '1820-01-01';
    document.getElementById('end-date').value = '1940-12-31';
}

// Update loading status on screen
function updateLoadingStatus(message) {
    const overlay = document.getElementById('loading-overlay');
    if (overlay) {
        const statusEl = overlay.querySelector('p:first-of-type');
        if (statusEl) {
            statusEl.textContent = message;
        }
    }
    console.log('STATUS:', message);
}

// Load and process data from the database
async function loadAndProcessData() {
    console.log('loadAndProcessData called');
    try {
        // Load the SQLite database from the repo
        updateLoadingStatus('Initialiserar sql.js...');
        await loadDatabase();

        updateLoadingStatus('Läser data från databas...');
        queryEventsFromDatabase();
        console.log(`Found ${filteredEvents.length} events in database`);

        // Hide loading overlay
        updateLoadingStatus('Rendering visualizations...');
        const overlay = document.getElementById('loading-overlay');
        if (overlay) {
            overlay.style.display = 'none';
        }

        console.log('Rendering visualizations...');
        // Render all visualizations with individual error handling
        try {
            console.log('Rendering map...');
            renderEventMap();
            console.log('Map rendered');
        } catch (e) {
            console.error('Error rendering map:', e);
        }

        try {
            console.log('Rendering time chart...');
            renderTimeChart();
            console.log('Time chart rendered');
        } catch (e) {
            console.error('Error rendering time chart:', e);
        }

        try {
            console.log('Rendering type chart...');
            renderTypeChart();
            console.log('Type chart rendered');
        } catch (e) {
            console.error('Error rendering type chart:', e);
        }

        try {
            console.log('Rendering events table...');
            renderEventsTable();
            console.log('Events table rendered');
        } catch (e) {
            console.error('Error rendering events table:', e);
        }

        console.log('All visualizations rendered');
    } catch (error) {
        console.error('Error loading database:', error);
        console.error('Error stack:', error.stack);
        const overlay = document.getElementById('loading-overlay');
        if (overlay) {
            overlay.innerHTML = `
                <div style="text-align: center; color: #e74c3c; padding: 20px;">
                    <h2>Fel vid laddning av databas</h2>
                    <p style="margin: 10px 0; font-weight: bold;">${error.message}</p>
                    <p style="font-size: 14px; color: #666;">Kontrollera konsolen för mer information.</p>
                    <button onclick="location.reload()" style="margin-top: 20px; padding: 10px 20px; cursor: pointer;">Försök igen</button>
                </div>
            `;
        }
    }
}

// Load the SQLite database using sql.js
async function loadDatabase() {
    console.log('Starting database load...');

    // Check if initSqlJs is available
    if (typeof initSqlJs === 'undefined') {
        throw new Error('sql.js library not loaded. Check if the CDN is accessible.');
    }

    console.log('Initializing sql.js...');
    // Initialize sql.js
    const SQL = await initSqlJs({
        locateFile: file => `https://cdnjs.cloudflare.com/ajax/libs/sql.js/1.8.0/${file}`
    });
    console.log('sql.js initialized');

    console.log('Fetching test.db...');
    // Fetch the database file
    const response = await fetch('test.db');
    if (!response.ok) {
        throw new Error(`Kunde inte ladda test.db. HTTP status: ${response.status}`);
    }

    console.log('Database file fetched, loading into memory...');
    const buffer = await response.arrayBuffer();
    console.log(`Database buffer size: ${buffer.byteLength} bytes`);

    // Load the database
    db = new SQL.Database(new Uint8Array(buffer));

    console.log('Database loaded successfully into memory');
}

// Query events from the database with JOINs
function queryEventsFromDatabase() {
    const sql = `
        SELECT
            e.id,
            e.date,
            e.size,
            l.name as location_name,
            l.coordinate_lat,
            l.coordinate_lon,
            et.name as event_type
        FROM event e
        LEFT JOIN location l ON e.location_id = l.id
        LEFT JOIN event_type et ON e.event_type_id = et.id
        ORDER BY e.date
    `;

    const results = db.exec(sql);

    if (results.length === 0) {
        filteredEvents = [];
        return;
    }

    const columns = results[0].columns;
    const values = results[0].values;

    // Convert SQL results to the format expected by visualizations
    filteredEvents = values.map(row => {
        const event = {};
        columns.forEach((col, idx) => {
            event[col] = row[idx];
        });

        return {
            id: event.id,
            date: new Date(event.date),
            size: event.size,
            location: event.location_name ? {
                name: event.location_name,
                coordinate_lat: event.coordinate_lat,
                coordinate_lon: event.coordinate_lon
            } : null,
            event_type: event.event_type,
            actors: [],
            sources: [],
            claims: []
        };
    });

    // Populate event type filter dropdown
    populateEventTypeFilter();

    console.log(`Loaded ${filteredEvents.length} events from database`);
}

// Note: Mock data generation removed - now querying from actual database

// Populate the event type filter dropdown with unique event types
function populateEventTypeFilter() {
    const eventTypeSelect = document.getElementById('event-type-filter');
    const eventTypes = [...new Set(filteredEvents.map(event => event.event_type))];

    eventTypes.sort().forEach(type => {
        const option = document.createElement('option');
        option.value = type;
        option.textContent = type;
        eventTypeSelect.appendChild(option);
    });
}

// Apply filters by querying the database
function applyFilters() {
    const startDate = document.getElementById('start-date').value;
    const endDate = document.getElementById('end-date').value;
    const eventType = document.getElementById('event-type-filter').value;

    // Build SQL query with WHERE clauses for filters
    let sql = `
        SELECT
            e.id,
            e.date,
            e.size,
            l.name as location_name,
            l.coordinate_lat,
            l.coordinate_lon,
            et.name as event_type
        FROM event e
        LEFT JOIN location l ON e.location_id = l.id
        LEFT JOIN event_type et ON e.event_type_id = et.id
        WHERE 1=1
    `;

    const params = [];

    if (startDate) {
        sql += ` AND e.date >= ?`;
        params.push(startDate);
    }

    if (endDate) {
        sql += ` AND e.date <= ?`;
        params.push(endDate);
    }

    if (eventType) {
        sql += ` AND et.name = ?`;
        params.push(eventType);
    }

    sql += ` ORDER BY e.date`;

    // Execute query with parameters
    const stmt = db.prepare(sql);
    stmt.bind(params);

    const filtered = [];
    while (stmt.step()) {
        const row = stmt.getAsObject();
        filtered.push({
            id: row.id,
            date: new Date(row.date),
            size: row.size,
            location: row.location_name ? {
                name: row.location_name,
                coordinate_lat: row.coordinate_lat,
                coordinate_lon: row.coordinate_lon
            } : null,
            event_type: row.event_type,
            actors: [],
            sources: [],
            claims: []
        });
    }
    stmt.free();

    // Re-render all visualizations with filtered data
    renderEventMap(filtered);
    renderTimeChart(filtered);
    renderTypeChart(filtered);
    renderEventsTable(filtered);
}

// Render events on the map
function renderEventMap(events = filteredEvents) {
    // Clear existing markers
    markers.forEach(marker => map.removeLayer(marker));
    markers = [];

    // Add new markers for events
    events.forEach(event => {
        if (event.location && event.location.coordinate_lat && event.location.coordinate_lon) {
            const size = event.size;

            // Determine marker color based on size
            let color;
            if (size > 3000) {
                color = '#FF5252'; // Red for large events
            } else if (size > 1000) {
                color = '#FFD54F'; // Yellow for medium events
            } else {
                color = '#69F0AE'; // Green for small events
            }

            const marker = L.circleMarker([event.location.coordinate_lat, event.location.coordinate_lon], {
                radius: Math.min(15, Math.max(5, size / 300)),
                fillColor: color,
                color: "#fff",
                weight: 1,
                opacity: 1,
                fillOpacity: 0.8
            });

            marker.bindPopup(`
                <b>${event.event_type}</b><br>
                Datum: ${new Date(event.date).toLocaleDateString('sv-SE')}<br>
                Storlek: ${event.size}<br>
                Plats: ${event.location.name}
            `);

            marker.addTo(map);
            markers.push(marker);
        }
    });
}

// Render time chart using D3.js
function renderTimeChart(events = filteredEvents) {
    // Clear previous chart
    d3.select("#time-chart").selectAll("*").remove();

    if (events.length === 0) return;

    // Group events by year (better for historical data spanning 120 years)
    const yearCounts = {};
    events.forEach(event => {
        const year = new Date(event.date).getFullYear();
        yearCounts[year] = (yearCounts[year] || 0) + 1;
    });

    // Convert to array for charting
    const data = Object.entries(yearCounts).map(([year, count]) => ({
        date: new Date(parseInt(year), 0, 1), // Jan 1st of each year
        count: count
    })).sort((a, b) => a.date - b.date);

    if (data.length === 0) return;

    // Set up dimensions and margins
    const margin = { top: 20, right: 30, bottom: 40, left: 50 };
    const width = document.getElementById('time-chart').clientWidth - margin.left - margin.right;
    const height = document.getElementById('time-chart').clientHeight - margin.top - margin.bottom;

    // Create SVG
    const svg = d3.select("#time-chart")
        .append("svg")
        .attr("width", width + margin.left + margin.right)
        .attr("height", height + margin.top + margin.bottom);

    const g = svg.append("g")
        .attr("transform", `translate(${margin.left},${margin.top})`);

    // Set up scales
    const xScale = d3.scaleTime()
        .domain(d3.extent(data, d => d.date))
        .range([0, width]);

    const yScale = d3.scaleLinear()
        .domain([0, d3.max(data, d => d.count)])
        .range([height, 0]);

    // Create line generator
    const line = d3.line()
        .x(d => xScale(d.date))
        .y(d => yScale(d.count))
        .curve(d3.curveMonotoneX);

    // Add the line
    g.append("path")
        .datum(data)
        .attr("fill", "none")
        .attr("stroke", "#3498db")
        .attr("stroke-width", 2)
        .attr("d", line);

    // Add x-axis
    g.append("g")
        .attr("transform", `translate(0,${height})`)
        .call(d3.axisBottom(xScale).ticks(5));

    // Add y-axis
    g.append("g")
        .call(d3.axisLeft(yScale));

    // Add axis labels
    g.append("text")
        .attr("transform", "rotate(-90)")
        .attr("y", 0 - margin.left)
        .attr("x", 0 - (height / 2))
        .attr("dy", "1em")
        .style("text-anchor", "middle")
        .text("Antal händelser");

    g.append("text")
        .attr("transform", `translate(${width / 2}, ${height + margin.top + 20})`)
        .style("text-anchor", "middle")
        .text("Datum");
}

// Render type chart using D3.js
function renderTypeChart(events = filteredEvents) {
    // Clear previous chart
    d3.select("#type-chart").selectAll("*").remove();

    if (events.length === 0) return;

    // Count events by type
    const typeCounts = {};
    events.forEach(event => {
        typeCounts[event.event_type] = (typeCounts[event.event_type] || 0) + 1;
    });

    // Convert to array for charting
    const data = Object.entries(typeCounts).map(([type, count]) => ({
        type: type,
        count: count
    }));

    if (data.length === 0) return;

    // Set up dimensions and margins
    const margin = { top: 20, right: 30, bottom: 40, left: 50 };
    const width = document.getElementById('type-chart').clientWidth - margin.left - margin.right;
    const height = document.getElementById('type-chart').clientHeight - margin.top - margin.bottom;

    // Create SVG
    const svg = d3.select("#type-chart")
        .append("svg")
        .attr("width", width + margin.left + margin.right)
        .attr("height", height + margin.top + margin.bottom);

    const g = svg.append("g")
        .attr("transform", `translate(${margin.left},${margin.top})`);

    // Set up scales
    const xScale = d3.scaleBand()
        .domain(data.map(d => d.type))
        .range([0, width])
        .padding(0.1);

    const yScale = d3.scaleLinear()
        .domain([0, d3.max(data, d => d.count)])
        .range([height, 0]);

    // Add bars
    g.selectAll(".bar")
        .data(data)
        .enter()
        .append("rect")
        .attr("class", "bar")
        .attr("x", d => xScale(d.type))
        .attr("width", xScale.bandwidth())
        .attr("y", d => yScale(d.count))
        .attr("height", d => height - yScale(d.count))
        .attr("fill", "#3498db");

    // Add x-axis
    g.append("g")
        .attr("transform", `translate(0,${height})`)
        .call(d3.axisBottom(xScale))
        .selectAll("text")
        .style("text-anchor", "end")
        .attr("dx", "-.8em")
        .attr("dy", ".15em")
        .attr("transform", "rotate(-45)");

    // Add y-axis
    g.append("g")
        .call(d3.axisLeft(yScale));

    // Add axis labels
    g.append("text")
        .attr("transform", "rotate(-90)")
        .attr("y", 0 - margin.left)
        .attr("x", 0 - (height / 2))
        .attr("dy", "1em")
        .style("text-anchor", "middle")
        .text("Antal händelser");
}

// Render events table
function renderEventsTable(events = filteredEvents) {
    const tableBody = document.querySelector('#events-table tbody');
    tableBody.innerHTML = '';

    // Take first 10 events for display
    const displayEvents = events.slice(0, 10);

    displayEvents.forEach(event => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${new Date(event.date).toLocaleDateString('sv-SE')}</td>
            <td>${event.event_type}</td>
            <td>${event.location ? event.location.name : 'Okänd'}</td>
            <td>${event.size}</td>
        `;
        tableBody.appendChild(row);
    });
}
