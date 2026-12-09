---
title: 雍熙CMS index.php 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 雍熙CMS
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/en3h15T2GKbEyNIQwL0q3DAz3cp8T6feqx-tD0nGgFqHEuI6_XqoqqQUABCSU5QnNMVCPg_LTOBXE-USu6LBQPU
references:
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://blog.csdn.net/qq_43645782/article/details/105963809
- https://ddpoc.com/DVB-2024-8240.html
---

# 雍熙CMS index.php 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/en3h15T2GKbEyNIQwL0q3DAz3cp8T6feqx-tD0nGgFqHEuI6_XqoqqQUABCSU5QnNMVCPg_LTOBXE-USu6LBQPU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：雍熙CMS
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

海雍熙信息技术有限公司开发的雍熙CMS是一款专业的网站内容管理系统。该系统的 index.php存在任意文件读取漏洞，攻击者可通过此漏洞读取服务器上的任意文件内容，导致敏感信息泄露，进一步可能引发更严重的安全问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://blog.csdn.net/qq_43645782/article/details/105963809
- https://ddpoc.com/DVB-2024-8240.html
