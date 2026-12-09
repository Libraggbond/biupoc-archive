---
title: Rancher /v3-public/localProviders/local 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: suse
product: Rancher
published: '2026-06-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nxv6MiQT7CFxC6wpa1qm-d7zEst-B9HjcVpLrwp53RQmKlu5mHPDT-OAkztjFmk2zo2PsDVzB5f8UdXOWllV6TEEK0IBmN8vctoBSK7UZQ
references:
- https://github.com/rancher/rancher/issues/49472
- https://ranchermanager.docs.rancher.com/zh/how-to-guides/new-user-guides/authentication-permissions-and-global-configuration/authentication-config/create-local-users
- https://github.com/rancher/rancher-docs/issues/174
- https://ranchermanager.docs.rancher.com/how-to-guides/new-user-guides/authentication-permissions-and-global-configuration/authentication-config/create-local-users
- https://fe.ax/cve-2021-36782/
- https://www.reddit.com/r/rancher/comments/1ck9oc6/rancher_default_password/
---

# Rancher /v3-public/localProviders/local 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nxv6MiQT7CFxC6wpa1qm-d7zEst-B9HjcVpLrwp53RQmKlu5mHPDT-OAkztjFmk2zo2PsDVzB5f8UdXOWllV6TEEK0IBmN8vctoBSK7UZQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：Rancher
- **收录日期**：2026-06-12
- **PoC 状态**：Not yet public

## 描述

Rancher 是 SUSE 公司推出的开源多集群编排平台，专为 Kubernetes 管理而设计，提供容器部署、应用管理、多集群管理、安全策略配置、监控告警等核心功能，广泛应用于企业容器化平台、云原生应用管理及大规模 Kubernetes 集群运维场景。Rancher /v3-public/localProviders/local?action=login 接口存在默认口令漏洞，攻击者可利用默认凭据登录系统后台，获取集群管理员权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/rancher/rancher/issues/49472
- https://ranchermanager.docs.rancher.com/zh/how-to-guides/new-user-guides/authentication-permissions-and-global-configuration/authentication-config/create-local-users
- https://github.com/rancher/rancher-docs/issues/174
- https://ranchermanager.docs.rancher.com/how-to-guides/new-user-guides/authentication-permissions-and-global-configuration/authentication-config/create-local-users
- https://fe.ax/cve-2021-36782/
- https://www.reddit.com/r/rancher/comments/1ck9oc6/rancher_default_password/
