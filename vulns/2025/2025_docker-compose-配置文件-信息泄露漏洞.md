---
title: Docker Compose 配置文件 信息泄露漏洞
cve: ''
severity: 中危
type: 信息泄露
vendor: ''
product: Docker Compose
published: '2025-07-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jW6ivdHbma8vdsUShcROs4Gt0UL1l44-nZYjSZ_ZGrNMKL4Ga1a8f18SCmzKKyGnx3arTkgV-fjOQ7mC938A1XZ-JtCe94AV0g
references:
- https://www.tenablecloud.cn/plugins/was/113168
- https://xygeni.io/zh-CN/blog/why-docker-compose-yml-is-a-security-risk-surface/
- https://tencentcloud.csdn.net/69eae02954b52172bc6f7727.html
- https://www.cnblogs.com/drstx/p/19974599
- https://medium.com/@anshubind89/when-i-found-a-docker-compose-yml-71192b9ed1bc
- https://nvd.nist.gov/vuln/detail/CVE-2025-62725
- https://github.com/docker/compose/security/advisories/GHSA-gv8h-7v7w-r22q
- https://www.secrss.com/articles/84500
- https://jrhytech.com/news/cybersecurityalert/833.html
- https://www.anquanke.com/post/id/312882
---

# Docker Compose 配置文件 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jW6ivdHbma8vdsUShcROs4Gt0UL1l44-nZYjSZ_ZGrNMKL4Ga1a8f18SCmzKKyGnx3arTkgV-fjOQ7mC938A1XZ-JtCe94AV0g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄露
- **影响产品**：Docker Compose
- **收录日期**：2025-07-29
- **PoC 状态**：Not yet public

## 描述

Docker Compose 是一个用于定义和运行多容器 Docker 应用的工具。它通过 YAML 文件配置服务，允许用户部署、组合和配置多个容器。由于配置文件可能被错误地公开在互联网上，攻击者可以通过访问这些文件获取敏感信息，例如服务配置、环境变量和凭据，从而导致信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.tenablecloud.cn/plugins/was/113168
- https://xygeni.io/zh-CN/blog/why-docker-compose-yml-is-a-security-risk-surface/
- https://tencentcloud.csdn.net/69eae02954b52172bc6f7727.html
- https://www.cnblogs.com/drstx/p/19974599
- https://medium.com/@anshubind89/when-i-found-a-docker-compose-yml-71192b9ed1bc
- https://nvd.nist.gov/vuln/detail/CVE-2025-62725
- https://github.com/docker/compose/security/advisories/GHSA-gv8h-7v7w-r22q
- https://www.secrss.com/articles/84500
- https://jrhytech.com/news/cybersecurityalert/833.html
- https://www.anquanke.com/post/id/312882
