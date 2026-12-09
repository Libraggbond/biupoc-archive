---
title: 深信服运维安全管理系统 /fort/system;help/SNMP/save_SNMP 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: 深信服
product: 深信服运维安全管理系统
published: '2026-03-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ESr1sUguO-zmDNLXPe75ADkxAe6ae8dGC6kCpmeaUKgYs2rBBtGrwqHxWkNLwUlTJig9wgrwK1KP4iqGARo-IRgCN61emM_sf5Gp2GznRqRT7A58FtxjTFCtu8N9ha8T0fzdgbHW8cW1EkRhEkln6Q
references:
- https://mrxn.net/jswz/sangfor_osm-SNMP-save_SNMP-rce.html
- https://www.secrss.com/articles/85117
- https://www.sangfor.com.cn/sec_center/details/5802e177c6a84e1eb7389809936a13fc
- https://mrxn.net/jswz/sangfor-osm-system-portal_login-rce.html
- https://stemcellsclinical.com/vulnerability?page=2
---

# 深信服运维安全管理系统 /fort/system;help/SNMP/save_SNMP 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ESr1sUguO-zmDNLXPe75ADkxAe6ae8dGC6kCpmeaUKgYs2rBBtGrwqHxWkNLwUlTJig9wgrwK1KP4iqGARo-IRgCN61emM_sf5Gp2GznRqRT7A58FtxjTFCtu8N9ha8T0fzdgbHW8cW1EkRhEkln6Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：深信服运维安全管理系统
- **收录日期**：2026-03-27
- **PoC 状态**：Not yet public

## 描述

深信服运维安全管理系统是深信服科技股份有限公司推出的一款面向企业级用户的综合运维安全管理平台，集成了日志审计、运维审计、数据库审计、网络审计、安全审计等核心功能模块，广泛应用于政府、金融、能源、交通、教育、医疗等各行各业的IT基础设施安全运维场景，帮助企业实现对IT系统的全面监控、审计和安全管理。该系统的 /fort/system;help/SNMP/save_SNMP 接口存在命令执行漏洞，攻击者可以通过构造恶意请求，在服务器端执行任意系统命令，获取服务器权限，进而完全控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/sangfor_osm-SNMP-save_SNMP-rce.html
- https://www.secrss.com/articles/85117
- https://www.sangfor.com.cn/sec_center/details/5802e177c6a84e1eb7389809936a13fc
- https://mrxn.net/jswz/sangfor-osm-system-portal_login-rce.html
- https://stemcellsclinical.com/vulnerability?page=2
