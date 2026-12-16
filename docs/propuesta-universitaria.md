# Propuesta Universitaria — Postgrado en Platform Engineering y DevOps con Kubernetes

---

## Resumen de la propuesta (máximo 250 palabras)

Este postgrado forma ingenieros capaces de diseñar, implementar y operar plataformas internas de desarrollo (IDP) basadas en Kubernetes a escala empresarial. El programa integra los fundamentos de DevOps con las prácticas avanzadas de Platform Engineering, cubriendo el ciclo completo: desde la infraestructura cloud y la programación para la automatización hasta los flujos GitOps, la observabilidad distribuida y la gestión multiclúster en entornos productivos.

Con 90 horas lectivas equivalentes a 12 créditos ECTS, impartidas en modalidad *live online*, el estudio se estructura en seis módulos y un proyecto final que progresan desde los fundamentos (DevOps, programación asistida por IA en Go/Python/Bash, redes, Git y cloud computing con AWS, Azure y GCP) hasta las capacidades avanzadas de plataforma (operators personalizados, hosted control planes, serverless y despliegues multi-cloud). El núcleo del programa es Kubernetes, con 30 horas dedicadas a la arquitectura, los building blocks, el almacenamiento, la red, la autenticación, la construcción de un clúster componente a componente y su operación en producción.

El programa incorpora las herramientas del ecosistema CNCF más demandadas por la industria: Terraform, Helm, ArgoCD, Prometheus, Grafana, OpenTelemetry, Istio, Traefik, HashiCorp Vault, External Secrets Operator, Crossplane, Tekton y KEDA, entre otras. El enfoque es eminentemente práctico: cada sesión combina teoría, demos en vivo y laboratorios guiados sobre entornos reales multi-cloud.

El perfil de salida capacita para ejercer como Platform Engineer, Site Reliability Engineer (SRE) o Kubernetes Architect, con cobertura directa de certificaciones oficiales como CKA, CKAD, CKS, Terraform Associate y Vault Associate.

---

## Competencia u otra información (máximo 250 palabras)

### Programas formativos similares

A nivel internacional existen programas comparables, aunque la mayoría se centran exclusivamente en Kubernetes sin cubrir el ciclo completo de Platform Engineering:

- **Linux Foundation — Kubernetes Certifications (CKA/CKAD/CKS):** Certificaciones de referencia que validan competencias técnicas en Kubernetes. Nuestro programa cubre directamente el temario de las tres certificaciones dentro de los módulos M3, M4 y M5.
- **CNCF — Platform Engineering Maturity Model:** Marco de referencia publicado por la CNCF que define los niveles de madurez en Platform Engineering. Nuestro programa se alinea con este modelo, desde el nivel inicial hasta el optimizado.
- **KubeCon + CloudNativeCon:** La conferencia de referencia del ecosistema cloud native, con más de 12.000 asistentes, evidencia la demanda creciente de profesionales especializados en Kubernetes y Platform Engineering.

### Documentos e informes de referencia

- El informe *State of Kubernetes 2025* de Datadog reporta que el 65% de las organizaciones operan Kubernetes en producción, con un crecimiento anual del 20%.
- El *Accelerate State of DevOps Report 2024* (Google/DORA) confirma que las organizaciones con prácticas DevOps maduras despliegan 208 veces más frecuentemente.
- El informe de Gartner *Platform Engineering Will Transform Software Development by 2027* proyecta que el 80% de las organizaciones de ingeniería tendrán equipos de plataforma.

### Páginas web de referencia

- https://kubernetes.io — Documentación oficial de Kubernetes
- https://www.cncf.io — Cloud Native Computing Foundation
- https://landscape.cncf.io — CNCF Cloud Native Landscape
- https://tag-app-delivery.cncf.io/whitepapers/platforms/ — CNCF Platform Engineering Whitepaper
- https://platformengineering.org — Platform Engineering Community
- https://dora.dev — DORA Metrics y State of DevOps Reports
- https://training.linuxfoundation.org/certification/certified-kubernetes-administrator-cka/ — Certificación CKA
- https://learn.hashicorp.com — Tutoriales Terraform y Vault

---

## Contenidos del estudio (máximo 6 puntos)

1. **Fundamentos DevOps, Platform Engineering y programación para infraestructura.** Contextualización del movimiento DevOps y su evolución hacia Platform Engineering. Competencias de programación en Bash, Python y Go orientadas a la automatización de infraestructura, desarrollo de CLIs y construcción de controladores para Kubernetes.

2. **Cloud Computing multi-proveedor e Infraestructura como Código.** Recursos fundamentales de AWS, Azure y GCP (computación, redes, almacenamiento, identidad y servicios gestionados). Terraform como herramienta central de aprovisionamiento declarativo multi-cloud: HCL, state management, módulos, testing y CI/CD. Redes, DNS y CDNs con Cloudflare. Control de versiones avanzado con Git.

3. **Contenedores y Kubernetes Core.** Ecosistema OCI: construcción de imágenes, runtimes, registros y seguridad. Arquitectura completa de Kubernetes: control plane, building blocks (workloads, configuración, scheduling), almacenamiento (PV/PVC, CSI), networking (Services, Ingress, Gateway API, CNI, Network Policies), autenticación (RBAC, OIDC, admission controllers) y construcción de un clúster componente a componente.

4. **Kubernetes en producción y ecosistema Cloud Native.** Operación de clústeres gestionados (EKS, GKE, AKS) y otros entornos. Application bundles (Helm, Kustomize). Infraestructura declarativa dentro de Kubernetes: ExternalDNS, cert-manager y Crossplane. Gestión de secrets con HashiCorp Vault y External Secrets Operator.

5. **Observabilidad, GitOps, CI/CD y networking avanzado.** Stack de observabilidad completo: Prometheus, Grafana (Loki, Tempo, Mimir), OpenTelemetry. GitOps con ArgoCD y Prow. Pipelines con Tekton. Networking avanzado con Traefik e Istio (service mesh). Estrategias de despliegue (canary, blue/green) con Argo Rollouts. Escalado de workloads (HPA, VPA, KEDA, Karpenter).

6. **Platform Engineering avanzado: operators, serverless y multi-cluster.** Construcción de operators personalizados con Kubebuilder/Operator SDK. Gestión del ciclo de vida de clústeres con Cluster API. Serverless con Knative. Hosted Control Planes (HyperShift, vCluster, Kamaji). Gestión y despliegue multi-cluster (Istio multicluster, Cilium Cluster Mesh, Submariner) y multi-cloud con Crossplane. Disaster Recovery con Velero.

---

## Objetivos del proceso de aprendizaje (máximo 6 puntos)

1. **Comprender y aplicar los principios de DevOps y Platform Engineering** para diseñar Internal Developer Platforms (IDP) que mejoren la Developer Experience, estableciendo golden paths, métricas DORA y estructuras organizativas basadas en Team Topologies. El estudiante será capaz de definir la estrategia de plataforma de una organización.

2. **Dominar la infraestructura cloud multi-proveedor y su gestión declarativa** aprovisionando y operando recursos en AWS, Azure y GCP mediante Terraform, con buenas prácticas de state management, modularización, testing y CI/CD. El estudiante podrá diseñar y mantener infraestructura multi-cloud de forma automatizada y auditable.

3. **Diseñar, desplegar y operar clústeres Kubernetes en entornos de producción,** comprendiendo en profundidad la arquitectura (control plane y data plane), los objetos fundamentales (workloads, storage, networking, RBAC), y las particularidades de cada proveedor cloud (EKS, GKE, AKS). El estudiante será capaz de construir un clúster desde cero y operar clústeres gestionados.

4. **Implementar estrategias completas de gestión de secrets, seguridad y observabilidad** desplegando HashiCorp Vault y External Secrets Operator para la gestión centralizada de credenciales, y un stack de observabilidad completo (Prometheus, Grafana, Loki, Tempo, OpenTelemetry) para la monitorización, alerting y troubleshooting de plataformas distribuidas.

5. **Establecer flujos de entrega continua basados en GitOps y networking avanzado,** implementando ArgoCD para la reconciliación declarativa, Tekton para pipelines CI/CD, y service meshes (Istio, Traefik) para la gestión avanzada del tráfico. El estudiante sabrá configurar estrategias de despliegue progresivo (canary, blue/green) con rollback automático basado en métricas.

6. **Construir y operar plataformas avanzadas multi-cluster y multi-cloud,** desarrollando operators personalizados con Operator Framework, gestionando el ciclo de vida de clústeres y orquestando despliegues distribuidos. El estudiante podrá diseñar arquitecturas de Disaster Recovery con Velero y estrategias de failover cross-region.
