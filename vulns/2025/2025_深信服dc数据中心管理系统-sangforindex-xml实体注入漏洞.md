---
title: 深信服DC数据中心管理系统 sangforindex XML实体注入漏洞
cve: ''
severity: 中危
type: XML注入
vendor: 深信服
product: 深信服
published: '2025-02-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8X2fp9M_B9SRWiEzIr0zh47p1S1ssQQeisVQVyHEViyis_xbaBaw93Eq-EHqA5Mu96YUwDqsc6h0ILaQZokJsHaVu1BvFBGWQrzX_jSyhCExW9TFQ2q_lrkFgiKI4HxALw
references:
- https://www.cnblogs.com/pursue-security/p/17666126.html
- https://www.ddpoc.com/DVB-2025-8807.html
- https://www.sangfor.com.cn/sec_center/details/4acda0c2552c40ab8c489d6c1e899456
- https://stack.chaitin.com/vuldb/detail/c5416583-03c6-40f7-928e-9b36f567b641
- https://www.cnblogs.com/1zzZ/p/17635721.html
- https://cn-sec.com/archives/2122794.html
- https://github.com/Threekiii/Awesome-POC
- https://bbs.decoyit.com/thread-590-1-1.html
- https://rivers.chaitin.cn/vuldb/c5416583-03c6-40f7-928e-9b36f567b641
- https://github.com/0day404/HV-2024-POC/blob/main/%E6%B7%B1%E4%BF%A1%E6%9C%8D%E6%95%B0%E6%8D%AE%E4%B8%AD%E5%BF%83%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20XML%20%E5%AE%9E%E4%BD%93%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cvedetails.com/cve/CVE-2023-7307/
---

# 深信服DC数据中心管理系统 sangforindex XML实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8X2fp9M_B9SRWiEzIr0zh47p1S1ssQQeisVQVyHEViyis_xbaBaw93Eq-EHqA5Mu96YUwDqsc6h0ILaQZokJsHaVu1BvFBGWQrzX_jSyhCExW9TFQ2q_lrkFgiKI4HxALw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XML注入
- **影响产品**：深信服
- **收录日期**：2025-02-19
- **PoC 状态**：Not yet public

## 描述

深信服数据中心管理系统DC为AC的外置数据中心，主要用于海量日志数据的异地扩展备份管理，多条件组合的高效查询，统计和趋势报表生成，设备运行状态监控等功能。深信服系统DC存在XML外部实体注入漏洞。由于后端对传入的XML对象进行了非预期内解析，攻击者可以利用该漏洞进行XML注入攻击，获取系统敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/pursue-security/p/17666126.html
- https://www.ddpoc.com/DVB-2025-8807.html
- https://www.sangfor.com.cn/sec_center/details/4acda0c2552c40ab8c489d6c1e899456
- https://stack.chaitin.com/vuldb/detail/c5416583-03c6-40f7-928e-9b36f567b641
- https://www.cnblogs.com/1zzZ/p/17635721.html
- https://cn-sec.com/archives/2122794.html
- https://github.com/Threekiii/Awesome-POC
- https://bbs.decoyit.com/thread-590-1-1.html
- https://rivers.chaitin.cn/vuldb/c5416583-03c6-40f7-928e-9b36f567b641
- https://github.com/0day404/HV-2024-POC/blob/main/%E6%B7%B1%E4%BF%A1%E6%9C%8D%E6%95%B0%E6%8D%AE%E4%B8%AD%E5%BF%83%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20XML%20%E5%AE%9E%E4%BD%93%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cvedetails.com/cve/CVE-2023-7307/
