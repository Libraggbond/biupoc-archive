---
title: 指挥调度管理平台logout.php存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 指挥调度管理平台
published: '2025-06-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2Pt-jr1p79TV8bgVtrEMN5KGZAh7BY1x9GPE1-YOHYz54TBG_7josekgGh1Uko0MvEiKOkZRD41WKskNM4SU923VF_NgQedh_WgwuQPBqUjanw
references:
- https://ddpoc.com/DVB-2025-9494.html
- https://ddpoc.com/DVB-2025-9702.html
- https://www.gm7.org/archives/32778
- https://deded.de/upload/hw%E6%BC%8F%E6%B4%9E%EF%BC%88%E7%9C%9F%EF%BC%89by%20AdySec_%E5%89%AF%E6%9C%AC%20(1).xlsx
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/Mr-xn/Penetration_Testing_POC
---

# 指挥调度管理平台logout.php存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2Pt-jr1p79TV8bgVtrEMN5KGZAh7BY1x9GPE1-YOHYz54TBG_7josekgGh1Uko0MvEiKOkZRD41WKskNM4SU923VF_NgQedh_WgwuQPBqUjanw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：指挥调度管理平台
- **收录日期**：2025-06-30
- **PoC 状态**：Not yet public

## 描述

指挥调度管理平台logout.php存在SQL注入漏洞，攻击者可以构造恶意sql语句获取服务器信息或权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-9494.html
- https://ddpoc.com/DVB-2025-9702.html
- https://www.gm7.org/archives/32778
- https://deded.de/upload/hw%E6%BC%8F%E6%B4%9E%EF%BC%88%E7%9C%9F%EF%BC%89by%20AdySec_%E5%89%AF%E6%9C%AC%20(1).xlsx
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/Mr-xn/Penetration_Testing_POC
