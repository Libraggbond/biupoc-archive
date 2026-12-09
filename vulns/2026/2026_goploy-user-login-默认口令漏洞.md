---
title: Goploy /user/login 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: ''
product: Goploy
published: '2026-07-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_jRjHe7Qe1Q8GXYpp4xc076yEcdD-bNEeK87zEp0ErrPXCyx_flgltG0KiUNo1xhVgpIeXpDLb9CQ4R8DjHf2g
references:
- https://www.ijiandao.com/tech/soft/464013.html
- https://github.com/zhenorzz/goploy
- https://www.goploy.icu/zh/
- https://www.kodemsecurity.com/cve-archive/cve-2026-53552
- https://securelayer7.net/lab/cve-2026-53553-goploy-path-traversal-file-read
---

# Goploy /user/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_jRjHe7Qe1Q8GXYpp4xc076yEcdD-bNEeK87zEp0ErrPXCyx_flgltG0KiUNo1xhVgpIeXpDLb9CQ4R8DjHf2g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：Goploy
- **收录日期**：2026-07-20
- **PoC 状态**：Not yet public

## 描述

Goploy 是一款开源自动化部署与运维平台，提供项目发布、CI/CD、服务器管理、终端、SFTP、监控、计划任务和 Nginx 管理等能力，常用于企业内部运维和代码发布场景。Goploy /user/login 接口存在默认口令风险，攻击者可利用默认凭据登录后台并获取系统管理权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ijiandao.com/tech/soft/464013.html
- https://github.com/zhenorzz/goploy
- https://www.goploy.icu/zh/
- https://www.kodemsecurity.com/cve-archive/cve-2026-53552
- https://securelayer7.net/lab/cve-2026-53553-goploy-path-traversal-file-read
