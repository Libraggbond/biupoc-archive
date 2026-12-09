---
title: 北京友数 CPAS 审计管理系统 /cpasm4/plugInManController/downPlugs 文件读取漏洞
cve: ''
severity: 中危
type: 文件读取
vendor: ''
product: 北京友数
published: '2025-05-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6Tw6JpoiyZrAtbR3IgBNuS9HvqYfCLSv5pbQrdMWPyn4G66rRsO4pV3KSJalwQdBJT7cCWAnhjA_vTg1_wYD9vnBcUQLhmPDjjUgRxr_sW7R-ChTDLX3gF5z9pf8vpyyfMO0dvNisUSl7tZZZx8ogkKVnbuovREA
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E5%8C%97%E4%BA%AC%E5%8F%8B%E6%95%B0%E8%81%9A%E7%A7%91%E6%8A%80/CPAS%E5%AE%A1%E8%AE%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3675756.html
- https://cn-sec.com/archives/3594975.html
- https://cn-sec.com/archives/3581278.html
- https://ddpoc.com/DVB-2024-8640.html
- https://github.com/adysec/POC/blob/main/wpoc/%E5%8C%97%E4%BA%AC%E5%8F%8B%E6%95%B0%E8%81%9A%E7%A7%91%E6%8A%80/CPAS%E5%AE%A1%E8%AE%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FgetCurserIfAllowLogin%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 北京友数 CPAS 审计管理系统 /cpasm4/plugInManController/downPlugs 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6Tw6JpoiyZrAtbR3IgBNuS9HvqYfCLSv5pbQrdMWPyn4G66rRsO4pV3KSJalwQdBJT7cCWAnhjA_vTg1_wYD9vnBcUQLhmPDjjUgRxr_sW7R-ChTDLX3gF5z9pf8vpyyfMO0dvNisUSl7tZZZx8ogkKVnbuovREA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取
- **影响产品**：北京友数
- **收录日期**：2025-05-16
- **PoC 状态**：Not yet public

## 描述

北京友数 CPAS 审计管理系统存在任意文件读取漏洞，攻击者通过构造特定请求可以读取服务器上的任意文件，可能导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E5%8C%97%E4%BA%AC%E5%8F%8B%E6%95%B0%E8%81%9A%E7%A7%91%E6%8A%80/CPAS%E5%AE%A1%E8%AE%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3675756.html
- https://cn-sec.com/archives/3594975.html
- https://cn-sec.com/archives/3581278.html
- https://ddpoc.com/DVB-2024-8640.html
- https://github.com/adysec/POC/blob/main/wpoc/%E5%8C%97%E4%BA%AC%E5%8F%8B%E6%95%B0%E8%81%9A%E7%A7%91%E6%8A%80/CPAS%E5%AE%A1%E8%AE%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FgetCurserIfAllowLogin%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
