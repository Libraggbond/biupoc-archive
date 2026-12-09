---
title: CapRover /api/v2/login 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: ''
product: CapRover
published: '2026-04-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Q4_mWvXUQdi8JT0KrBTfY14sjXG9WZmpK4sWoIY3vvs2CyLVS1fAZY6NRLA0lFDa_8y3B37YLOT1Cd2aNiK0z-jubn0
references:
- https://pentest-tools.com/vulnerabilities-exploits/caprover-default-login_24307
- https://caprover.com/docs/best-practices.html
- https://caprover.com/docs/get-started.html
- https://s4e.io/tools/caprover-default-login-scanner
- https://github.com/caprover/caprover/issues/918
- https://github.com/caprover/caprover/issues/408
---

# CapRover /api/v2/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Q4_mWvXUQdi8JT0KrBTfY14sjXG9WZmpK4sWoIY3vvs2CyLVS1fAZY6NRLA0lFDa_8y3B37YLOT1Cd2aNiK0z-jubn0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：CapRover
- **收录日期**：2026-04-30
- **PoC 状态**：Not yet public

## 描述

CapRover 是一个开源的轻量级 PaaS 平台，提供了类似 Heroku 的应用部署体验。该产品基于 Docker 和 Nginx 构建，支持一键部署 Node.js、Python、PHP 等多种语言的应用程序，内置负载均衡、自动 SSL 证书管理和集群化部署功能，广泛应用于个人开发者、初创团队和中小企业的快速应用交付场景。CapRover /api/v2/login 接口存在默认口令漏洞，攻击者可利用默认凭据直接登录管理后台。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/caprover-default-login_24307
- https://caprover.com/docs/best-practices.html
- https://caprover.com/docs/get-started.html
- https://s4e.io/tools/caprover-default-login-scanner
- https://github.com/caprover/caprover/issues/918
- https://github.com/caprover/caprover/issues/408
