# Microsoft Learn references for Azure Platform Engineering

Use these first-party sources for Azure-specific guidance. Recheck them for current service behavior, regional availability, limits, pricing, and product status when making a concrete recommendation.

## Architecture and governance

- [What is the Azure Well-Architected Framework?](https://learn.microsoft.com/azure/well-architected/what-is-well-architected-framework) — five workload-quality pillars and trade-offs.
- [What is an Azure landing zone?](https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/) — platform and workload landing-zone concepts, governance, and shared capabilities.
- [Azure landing zone design areas](https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/design-areas) — organizational requirements that influence landing-zone design.

## Identity and access

- [Managed identities for Azure resources](https://learn.microsoft.com/entra/identity/managed-identities-azure-resources/overview) — system-assigned and user-assigned identity behavior and use.
- [What is Azure role-based access control (Azure RBAC)?](https://learn.microsoft.com/azure/role-based-access-control/overview) — principals, role definitions, and scope.
- [Understand scope for Azure RBAC](https://learn.microsoft.com/azure/role-based-access-control/scope-overview) — management group, subscription, resource group, and resource scopes.

## Infrastructure as code and deployment preview

- [Best practices for Bicep](https://learn.microsoft.com/azure/azure-resource-manager/bicep/best-practices) — parameterization, naming, dependencies, resource definitions, and secure outputs.
- [Bicep deployment what-if](https://learn.microsoft.com/azure/azure-resource-manager/bicep/deploy-what-if) — preview behavior, limits, permissions, and interpretation caveats.

## Observability and cost

- [Azure Monitor overview](https://learn.microsoft.com/azure/azure-monitor/fundamentals/overview) — telemetry collection and monitoring capabilities.
- [Application Insights overview](https://learn.microsoft.com/azure/azure-monitor/app/app-insights-overview) — application performance monitoring and OpenTelemetry support.
- [Cost Management overview](https://learn.microsoft.com/azure/cost-management-billing/cost-management-billing-overview) — cost planning, analysis, and management.
- [Create and manage budgets](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets) — budget and alert behavior; budgets notify but do not stop consumption.

## Source adaptation notes

The Azure Platform Architect pilot is informed by the AIDLC platform-agent source and its infrastructure, Well-Architected, and cost knowledge files. AWS-specific service mappings, pricing examples, and CDK practices are not treated as Azure guidance. The source originals remain under `upstream/aidlc-workflows/` and are tracked in `docs/source-manifest.csv`.
