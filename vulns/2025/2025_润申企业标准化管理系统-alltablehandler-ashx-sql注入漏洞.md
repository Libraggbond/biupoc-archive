---
title: 润申企业标准化管理系统 AllTableHandler.ashx SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 润申企业标准化管理系统
published: '2025-05-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/U-FWu6YJ3yXf_cS70kJGAWXzS7L3A8GNGN1aln-huKtzMUUuFcm65kkOS8QGc4BJydJlkLivL1P4waH7VJBVwyNlV2KSoGzBhnFmKcBycazhCtprsuhx6s5kXHBq4d9ndA
references:
- https://gravity.vd.wiki/list/bec/
- https://www.gm7.org/archives/32778
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://security.zone.ci/vulns/msec/307845.html
- https://www.ddpoc.com/DVB-2023-4150.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B6%A6%E7%94%B3%E4%BF%A1%E6%81%AF%E7%A7%91%E6%8A%80ERP%E7%B3%BB%E7%BB%9F/%E6%B6%A6%E7%94%B3%E4%BF%A1%E6%81%AF%E7%A7%91%E6%8A%80ERP%E7%B3%BB%E7%BB%9FDefaultHandler.ashx%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-22507
---

# 润申企业标准化管理系统 AllTableHandler.ashx SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/U-FWu6YJ3yXf_cS70kJGAWXzS7L3A8GNGN1aln-huKtzMUUuFcm65kkOS8QGc4BJydJlkLivL1P4waH7VJBVwyNlV2KSoGzBhnFmKcBycazhCtprsuhx6s5kXHBq4d9ndA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：润申企业标准化管理系统
- **收录日期**：2025-05-12
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gravity.vd.wiki/list/bec/
- https://www.gm7.org/archives/32778
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://security.zone.ci/vulns/msec/307845.html
- https://www.ddpoc.com/DVB-2023-4150.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B6%A6%E7%94%B3%E4%BF%A1%E6%81%AF%E7%A7%91%E6%8A%80ERP%E7%B3%BB%E7%BB%9F/%E6%B6%A6%E7%94%B3%E4%BF%A1%E6%81%AF%E7%A7%91%E6%8A%80ERP%E7%B3%BB%E7%BB%9FDefaultHandler.ashx%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-22507
