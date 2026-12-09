---
title: 哪吒监控面板 /api/v1/login 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: ''
product: 哪吒监控面板
published: '2026-05-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YRKwSx-Wa3RKtdXAZ0BNq-zJJGh430XQBuHJUIZ3RVR27YrbJr-5sGLXtOWEKS3w38lgzJxlYwclfznQeQD7RuXkPYnvU73QCG2XcVPl
references:
- https://get-shell.com/6396.html
- https://nezha.wiki/guide/api.html
- https://nezha.wiki/en_US/guide/q13.html
- https://www.nodeseek.com/post-318219-1
- https://blog.iqzhi.com/posts/nezha-v1/
- https://securelayer7.net/lab/cve-2026-53519-nezha-monitoring-preauth-path-traversal-jwt-secret-leak
- https://www.endorlabs.com/vulnerability/cve-2026-46716
---

# 哪吒监控面板 /api/v1/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YRKwSx-Wa3RKtdXAZ0BNq-zJJGh430XQBuHJUIZ3RVR27YrbJr-5sGLXtOWEKS3w38lgzJxlYwclfznQeQD7RuXkPYnvU73QCG2XcVPl) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：哪吒监控面板
- **收录日期**：2026-05-29
- **PoC 状态**：Not yet public

## 描述

哪吒监控面板是开源的服务器监控与运维管理平台，提供服务器状态监控、告警通知、性能分析等功能，支持多种操作系统和云平台。哪吒监控面板存在默认口令漏洞，系统预设管理员账户 admin/admin，攻击者可直接利用这些凭据登录系统获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://get-shell.com/6396.html
- https://nezha.wiki/guide/api.html
- https://nezha.wiki/en_US/guide/q13.html
- https://www.nodeseek.com/post-318219-1
- https://blog.iqzhi.com/posts/nezha-v1/
- https://securelayer7.net/lab/cve-2026-53519-nezha-monitoring-preauth-path-traversal-jwt-secret-leak
- https://www.endorlabs.com/vulnerability/cve-2026-46716
