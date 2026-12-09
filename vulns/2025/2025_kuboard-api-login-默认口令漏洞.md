---
title: Kuboard /api/login 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令,两高一弱2025
vendor: kuboard
product: Kuboard
published: '2025-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QIQKm18W5x93o5Yvz3wJbh4m0S3iDtYzA0skO0MwLkeGRInhsfq2Jrwu_PTi0CIIv0D9wcOZhwCzzPEJfOJQVw
references:
- https://github.com/ibaiw/2023Hvv/blob/main/Kuboard%E9%BB%98%E8%AE%A4%E5%8F%A3%E4%BB%A4.md
- https://www.cnblogs.com/dxmao/articles/17674294.html
- https://cloud.tencent.com/developer/article/2326775
- https://www.cnblogs.com/yanshicheng/p/15808357.html
- https://github.com/eip-work/kuboard-press/issues/590
- https://eoekun.top/2025/04/kuboard%E6%A8%A1%E6%8B%9F%E7%99%BB%E5%BD%95%E8%BF%9B%E8%A1%8C%E8%83%BD%E5%8A%9B%E9%9B%86%E6%88%90
- https://github.com/eip-work/kuboard-press/issues/297
---

# Kuboard /api/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QIQKm18W5x93o5Yvz3wJbh4m0S3iDtYzA0skO0MwLkeGRInhsfq2Jrwu_PTi0CIIv0D9wcOZhwCzzPEJfOJQVw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令,两高一弱2025
- **影响产品**：Kuboard
- **收录日期**：2025-11-21
- **PoC 状态**：Not yet public

## 描述

该漏洞允许攻击者通过使用默认的管理员账户凭据（admin/Kuboard123）登录受影响的Kuboard系统，可能导致敏感信息泄露、权限提升以及系统被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/ibaiw/2023Hvv/blob/main/Kuboard%E9%BB%98%E8%AE%A4%E5%8F%A3%E4%BB%A4.md
- https://www.cnblogs.com/dxmao/articles/17674294.html
- https://cloud.tencent.com/developer/article/2326775
- https://www.cnblogs.com/yanshicheng/p/15808357.html
- https://github.com/eip-work/kuboard-press/issues/590
- https://eoekun.top/2025/04/kuboard%E6%A8%A1%E6%8B%9F%E7%99%BB%E5%BD%95%E8%BF%9B%E8%A1%8C%E8%83%BD%E5%8A%9B%E9%9B%86%E6%88%90
- https://github.com/eip-work/kuboard-press/issues/297
