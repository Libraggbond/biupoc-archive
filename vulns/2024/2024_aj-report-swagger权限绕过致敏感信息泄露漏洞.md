---
title: AJ-Report swagger权限绕过致敏感信息泄露漏洞
cve: ''
severity: 高危
type: 鉴权绕过
vendor: anji-plus
product: AJ-Report
published: '2024-05-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kbWPiDEes6u8ODaEERyavwkf8lO5GNN5oxhp7bHYDn_4XpBUN66qeZCAJY9szxLLQ0QuHZlTSFj_9usn4ND_BENBgKzBWUzcou3VWfRNiYATNeo
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/AJ-Report-%E8%AE%A4%E8%AF%81%E7%BB%95%E8%BF%87%E4%B8%8E%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CNVD-2024-15077.md
- https://cloud.tencent.com/developer/article/2419692
- https://www.cnblogs.com/Rainy-Day/p/18220776
- https://vulncheck.com/advisories/aj-report-swagger
- https://cloud.tencent.com/developer/article/2450759
- https://blog.csdn.net/weixin_57443487/article/details/141281559
- https://xz.aliyun.com/t/14460
- https://github.com/advisories/GHSA-29j3-7mhp-wmwm
- https://avd.aliyun.com/detail?id=AVD-2024-7314
- https://github.com/adysec/POC/blob/main/wpoc/AJ-Report/AJ-Report%E5%BC%80%E6%BA%90%E6%95%B0%E6%8D%AE%E5%A4%A7%E5%B1%8F%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
---

# AJ-Report swagger权限绕过致敏感信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kbWPiDEes6u8ODaEERyavwkf8lO5GNN5oxhp7bHYDn_4XpBUN66qeZCAJY9szxLLQ0QuHZlTSFj_9usn4ND_BENBgKzBWUzcou3VWfRNiYATNeo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：鉴权绕过
- **影响产品**：AJ-Report
- **收录日期**：2024-05-28
- **PoC 状态**：Not yet public

## 描述

AJ-Report是anji-plus开源的一个完全开源，拖拽编辑的可视化设计工具。 AJ-Report 1.4.1及之前版本存在权限绕过漏洞，可导致/dataSource/pageList路径下的数据库敏感信息泄露，包括数据库连接地址，用户名，密码等

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/AJ-Report-%E8%AE%A4%E8%AF%81%E7%BB%95%E8%BF%87%E4%B8%8E%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CNVD-2024-15077.md
- https://cloud.tencent.com/developer/article/2419692
- https://www.cnblogs.com/Rainy-Day/p/18220776
- https://vulncheck.com/advisories/aj-report-swagger
- https://cloud.tencent.com/developer/article/2450759
- https://blog.csdn.net/weixin_57443487/article/details/141281559
- https://xz.aliyun.com/t/14460
- https://github.com/advisories/GHSA-29j3-7mhp-wmwm
- https://avd.aliyun.com/detail?id=AVD-2024-7314
- https://github.com/adysec/POC/blob/main/wpoc/AJ-Report/AJ-Report%E5%BC%80%E6%BA%90%E6%95%B0%E6%8D%AE%E5%A4%A7%E5%B1%8F%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
