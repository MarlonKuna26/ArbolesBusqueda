document.addEventListener("DOMContentLoaded", () => {
    const buttons = document.querySelectorAll('.method-btn');
    const statsPanel = document.getElementById('stats-panel');
    const container = document.getElementById('tree-container');
    const speedSlider = document.getElementById('speed-slider');
    
    let currentSimulation = null;
    let svg = null;
    let g = null;
    let zoom = null;

    buttons.forEach(btn => {
        btn.addEventListener('click', () => {
            // Activar botón
            buttons.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            
            const method = btn.getAttribute('data-method');
            const title = btn.innerText;
            document.getElementById('current-method-title').innerText = "Animando: " + title;
            
            fetchDataAndAnimate(method);
        });
    });

    async function fetchDataAndAnimate(method) {
        // Limpiar lienzo anterior
        if (currentSimulation) clearTimeout(currentSimulation);
        container.innerHTML = '';
        statsPanel.style.display = 'none';
        
        try {
            const metaFila = document.getElementById('meta-fila').value;
            const metaCol = document.getElementById('meta-col').value;
            const inicioFila = document.getElementById('inicio-fila').value;
            const inicioCol = document.getElementById('inicio-col').value;
            
            const response = await fetch('/api/buscar', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ 
                    metodo: method,
                    meta_fila: metaFila,
                    meta_columna: metaCol,
                    inicio_fila: inicioFila,
                    inicio_columna: inicioCol
                })
            });
            const data = await response.json();
            
            // Iniciar animación con los nodos del árbol
            animateTree(data);
        } catch (error) {
            console.error("Error fetching data:", error);
            container.innerHTML = '<div class="placeholder-text" style="color:red">Error al conectar con el servidor Python. Asegúrate de que app.py esté corriendo.</div>';
        }
    }

    function animateTree(data) {
        const width = container.clientWidth;
        const height = container.clientHeight;
        
        zoom = d3.zoom().on("zoom", (e) => g.attr("transform", e.transform));
        
        svg = d3.select("#tree-container").append("svg")
            .attr("width", width)
            .attr("height", height)
            .call(zoom);
            
        g = svg.append("g")
            .attr("transform", `translate(0, ${height/2})`); // Centro izquierdo
            
        const treeLayout = d3.tree().nodeSize([40, 60]); // Espacio entre nodos
        
        // Mezclar ambos árboles (para bidireccional) para que se animen al mismo tiempo
        let nodosList = [];
        let a1 = data.arbol_nodos || [];
        let a2 = data.arbol_secundario_nodos || [];
        let i1 = 0, i2 = 0;
        while(i1 < a1.length || i2 < a2.length) {
            if(i1 < a1.length) nodosList.push(a1[i1++]);
            if(i2 < a2.length) nodosList.push(a2[i2++]);
        }
        
        // Si el árbol es inmenso, limitamos la animación 
        let isHuge = nodosList.length > 500;
        
        // Calcular posiciones de las raíces para que choquen exactamente
        let root1X = 50;
        let root2X = width - 50;
        if (data.arbol_secundario_nodos && data.arbol_secundario_nodos.length > 0) {
            const posInicio = new Set(data.arbol_nodos.map(n => n.posicion));
            const intersectionNodeMeta = data.arbol_secundario_nodos.find(n => posInicio.has(n.posicion));
            if (intersectionNodeMeta) {
                const depth2 = intersectionNodeMeta.profundidad;
                const intersectionNodeInicio = data.arbol_nodos.find(n => n.posicion === intersectionNodeMeta.posicion);
                const depth1 = intersectionNodeInicio ? intersectionNodeInicio.profundidad : 0;
                
                root1X = (width/2) - (depth1 * 60);
                root2X = (width/2) + (depth2 * 60);
            }
        }
        const layoutInfo = { root1X, root2X };
        
        let currentNodes = [];
        let i = 0;
        
        function tick() {
            if (i >= nodosList.length) {
                // Termino la animacion, mostrar estadisticas
                showStats(data);
                return;
            }
            
            // Añadir el siguiente nodo
            currentNodes.push(nodosList[i]);
            updateD3(currentNodes, treeLayout, data, layoutInfo);
            
            i++;
            
            // Velocidad
            let speed = parseInt(speedSlider.max) - parseInt(speedSlider.value) + 10;
            if (isHuge) speed = 1; // Si es gigante, va rapidisimo
            
            // Si es gigante, dibujamos de a varios por frame para no tardar horas
            if (isHuge && i < nodosList.length) {
                let chunks = Math.floor(nodosList.length / 100);
                for(let c=0; c<chunks && i < nodosList.length; c++){
                    currentNodes.push(nodosList[i]);
                    i++;
                }
            }
            
            currentSimulation = setTimeout(tick, speed);
        }
        
        tick();
    }

    function updateD3(currentNodes, treeLayout, data, layoutInfo) {
        try {
            const width = container.clientWidth;
            
            let nodesInicio = currentNodes.filter(n => n.origen === "inicio");
            let nodesMeta = currentNodes.filter(n => n.origen === "meta");
            
            let allDescendants = [];
            let allLinks = [];
            
            if (nodesInicio.length > 0) {
                const root1 = d3.stratify().id(d => d.id).parentId(d => d.padre)(nodesInicio);
                const tree1 = treeLayout(root1);
                
                tree1.each(d => {
                    let temp = d.x;
                    d.x = layoutInfo.root1X + d.y; // shift right based on pre-calculated root
                    d.y = temp;
                });
                
                allDescendants = allDescendants.concat(tree1.descendants());
                allLinks = allLinks.concat(tree1.links());
            }
            
            if (nodesMeta.length > 0) {
                const root2 = d3.stratify().id(d => d.id).parentId(d => d.padre)(nodesMeta);
                const tree2 = treeLayout(root2);
                
                tree2.each(d => {
                    let temp = d.x;
                    d.x = layoutInfo.root2X - d.y; // shift left based on pre-calculated root
                    d.y = temp;
                });
                
                allDescendants = allDescendants.concat(tree2.descendants());
                allLinks = allLinks.concat(tree2.links());
            }
            
            // Enlaces
            const link = g.selectAll(".link")
                .data(allLinks, d => d.source.id + "-" + d.target.id);
                
            link.enter().insert("path", "g")
                .attr("class", "link")
                .attr("d", d3.linkHorizontal()
                    .x(d => d.x)
                    .y(d => d.y))
                .style("opacity", 0)
                .transition().duration(200)
                .style("opacity", 1);
                
            // Nodos
            const node = g.selectAll(".node")
                .data(allDescendants, d => d.id);
                
            const nodeEnter = node.enter().append("g")
                .attr("class", d => `node ${!d.parent ? 'root' : (!d.children ? 'leaf' : '')}`)
                .attr("transform", d => `translate(${d.x},${d.y})`)
                .style("opacity", 0);
                
            nodeEnter.append("circle")
                .attr("r", d => (d.data.posicion === data.inicio_pos || d.data.posicion === data.meta_pos) ? 8 : 5)
                .style("stroke", d => d.data.posicion === data.meta_pos ? "#f59e0b" : null) // Naranja para la meta
                .style("fill", d => d.data.posicion === data.meta_pos ? "rgba(245, 158, 11, 0.2)" : null);
                
            // Las etiquetas
            nodeEnter.each(function(d) {
                if (currentNodes.length < 200 || data.inicio_pos === d.data.posicion || data.meta_pos === d.data.posicion) {
                    d3.select(this).append("text")
                        .attr("dy", 3)
                        .attr("x", d.data.origen === "meta" ? -12 : 12)
                        .style("text-anchor", d.data.origen === "meta" ? "end" : "start")
                        .text(d.data.posicion);
                }
            });
                
            nodeEnter.transition().duration(200).style("opacity", 1);
            
            // Actualizar posiciones de nodos existentes
            node.transition().duration(200)
                .attr("transform", d => `translate(${d.x},${d.y})`);
                
            link.transition().duration(200)
                .attr("d", d3.linkHorizontal()
                    .x(d => d.x)
                    .y(d => d.y));

        } catch(e) {
            // Ignorar errores temporales de stratify mientras se arma
        }
    }

    function showStats(data) {
        statsPanel.style.display = 'flex';
        
        // Animacion numerica
        d3.select("#stat-nodos-gen").transition().tween("text", function() {
            const i = d3.interpolateRound(0, data.nodos_generados);
            return function(t) { this.textContent = i(t); };
        }).duration(1000);
        
        d3.select("#stat-nodos-mem").text(data.nodos_visitados);
        d3.select("#stat-pasos").text(data.pasos);
        d3.select("#stat-pasos-objetivo").text(data.pasos_hasta_objetivo);
        
        document.getElementById('stat-tiempo').innerText = data.complejidad_tiempo;
        document.getElementById('stat-espacio').innerText = data.complejidad_espacio;
        
        let pathHtml = "";
        if (data.mejor_solucion && data.mejor_solucion.length > 0) {
            pathHtml = data.mejor_solucion.map(p => `<span>${p.join(',')}</span>`).join(" ➔ ");
            
            // Highlight optimal path on the D3 SVG
            const optimalStr = JSON.stringify(data.mejor_solucion);
            const optimalSet = new Set(data.mejor_solucion.map(p => `(${p[0]}, ${p[1]})`));
            
            let allSuboptimalSets = [];
            let suboptimalHtml = "";
            if (data.soluciones) {
                let count = 1;
                data.soluciones.forEach(sol => {
                    if (JSON.stringify(sol) !== optimalStr) {
                        allSuboptimalSets.push(new Set(sol.map(p => `(${p[0]}, ${p[1]})`)));
                        suboptimalHtml += `<div class="suboptimal-path"><strong>Ruta Válida ${count}:</strong> ${sol.map(p => p.join(',')).join(" ➔ ")}</div>`;
                        count++;
                    }
                });
            }
            if (allSuboptimalSets.length === 0) {
                suboptimalHtml = "<div class='suboptimal-path' style='color:#64748b; background:transparent; border:none; font-family:sans-serif;'>No se encontraron rutas alternativas que lleguen a la meta.</div>";
            }
            document.getElementById('suboptimal-paths').innerHTML = suboptimalHtml;
            
            const inSuboptimal = (pos) => allSuboptimalSets.some(set => set.has(pos));
            
            // Resaltar nodos óptimos y subóptimos
            g.selectAll(".node")
                .classed("optimal", d => optimalSet.has(d.data.posicion))
                .classed("suboptimal", d => !optimalSet.has(d.data.posicion) && inSuboptimal(d.data.posicion));
                
            // Resaltar enlaces óptimos y subóptimos
            g.selectAll(".link")
                .classed("optimal", d => optimalSet.has(d.source.data.posicion) && optimalSet.has(d.target.data.posicion))
                .classed("suboptimal", d => {
                    if (optimalSet.has(d.source.data.posicion) && optimalSet.has(d.target.data.posicion)) return false;
                    return inSuboptimal(d.source.data.posicion) && inSuboptimal(d.target.data.posicion);
                });
                
        } else {
            pathHtml = "No se encontró solución.";
        }
        document.getElementById('optimal-path').innerHTML = pathHtml;
    }
});
