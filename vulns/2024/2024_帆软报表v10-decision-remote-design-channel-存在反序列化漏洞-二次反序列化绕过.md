---
title: 帆软报表v10 /decision/remote/design/channel 存在反序列化漏洞(二次反序列化绕过)
cve: ''
severity: 高危
type: 反序列化漏洞
vendor: 帆软
product: 帆软FineReport报表
published: '2024-08-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vlrW43U754dTj2w4bxg5ul7LRD_wMYKZYT1dYgQhKsu4MF4qkJhzlITN1dRwJ8aWASLjuQ8fUPSzln_in-CaMDdIBazBfKpCVw7Ek74vGJVl-prHttJcNrYZajSy4-SEI3Hyp2wrokdI9oxeyDshZOrwNQ
references:
- https://ddpoc.com/DVB-2024-7851.html
- https://help.fanruan.com/finereport/edition-view-56151-32.html
- https://github.com/ax1sX/SecurityList/blob/main/Java_OA/FineReportAudit.md
- https://avd.aliyun.com/detail?id=AVD-2022-1395693
- https://help.fanruan.com/finebi5.1/doc-view-1868.html
- https://blog.csdn.net/qq_51295677/article/details/131789320
- https://zhuanlan.zhihu.com/p/4179583157
- https://rivers.chaitin.cn/blog/cqgutih0lne7jdu9ufhg
---

# 帆软报表v10 /decision/remote/design/channel 存在反序列化漏洞(二次反序列化绕过)

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vlrW43U754dTj2w4bxg5ul7LRD_wMYKZYT1dYgQhKsu4MF4qkJhzlITN1dRwJ8aWASLjuQ8fUPSzln_in-CaMDdIBazBfKpCVw7Ek74vGJVl-prHttJcNrYZajSy4-SEI3Hyp2wrokdI9oxeyDshZOrwNQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：反序列化漏洞
- **影响产品**：帆软FineReport报表
- **收录日期**：2024-08-08
- **PoC 状态**：Not yet public

## 描述

帆软报表软件（FineReport）是一款纯Java编写的，集数据展示(报表)和数据录入(表单)功能于一身的企业级web报表工具。帆软报表v10存在前台反序化漏洞，新版本存在黑名单限制，通过二次反序列化绕过限制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2024-7851.html
- https://help.fanruan.com/finereport/edition-view-56151-32.html
- https://github.com/ax1sX/SecurityList/blob/main/Java_OA/FineReportAudit.md
- https://avd.aliyun.com/detail?id=AVD-2022-1395693
- https://help.fanruan.com/finebi5.1/doc-view-1868.html
- https://blog.csdn.net/qq_51295677/article/details/131789320
- https://zhuanlan.zhihu.com/p/4179583157
- https://rivers.chaitin.cn/blog/cqgutih0lne7jdu9ufhg
