---
title: 深信服运维安全管理系统 /fort/outServices;help/generate_certificate 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: 深信服
product: 深信服运维安全管理系统
published: '2026-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Q7aKHqnGdf_qMb2-cp2jzv9PGtA8thdacq78xpGNThp_u1D9oCrcD1CMWNbJcEV692GpL-vrBBMqg-SNKMkLVYCwwpNx72ExKtZZOrIS6KCF3MIkZheHHPRHZ_d_HOni34krfgfdW6uUEhGimFsDT0XKeo5-MpwIkIcj
references:
- https://mrxn.net/jswz/sangfor_osm-outServices-generate_certificate-rce.html
- https://www.secrss.com/articles/85117
- https://www.sangfor.com.cn/sec_center/details/5802e177c6a84e1eb7389809936a13fc
- https://cn-sec.com/archives/4700200.html
- https://mrxn.net/jswz/sangfor-osm-protocol-session-rce.html
- https://mrxn.net/jswz/sangfor-osm-system-portal_login-rce.html
---

# 深信服运维安全管理系统 /fort/outServices;help/generate_certificate 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Q7aKHqnGdf_qMb2-cp2jzv9PGtA8thdacq78xpGNThp_u1D9oCrcD1CMWNbJcEV692GpL-vrBBMqg-SNKMkLVYCwwpNx72ExKtZZOrIS6KCF3MIkZheHHPRHZ_d_HOni34krfgfdW6uUEhGimFsDT0XKeo5-MpwIkIcj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：深信服运维安全管理系统
- **收录日期**：2026-04-03
- **PoC 状态**：Not yet public

## 描述

深信服运维安全管理系统是深信服科技（Sangfor）推出的企业级网络安全集中管理平台，提供集中安全管理、补丁管理、策略管理、漏洞扫描、安全审计等功能，基于Tomcat架构部署，提供Web管理界面用于设备配置和安全策略下发，广泛应用于政府、金融、教育、企业等行业的网络安全集中管控场景。深信服运维安全管理系统的 /fort/outServices;help/generate_certificate 接口存在命令执行漏洞，攻击者可通过 mailAdd 参数利用管道符绕过过滤注入任意系统命令，获取设备控制权限，严重威胁网络安全。影响版本为低于3.0.12 20241106。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/sangfor_osm-outServices-generate_certificate-rce.html
- https://www.secrss.com/articles/85117
- https://www.sangfor.com.cn/sec_center/details/5802e177c6a84e1eb7389809936a13fc
- https://cn-sec.com/archives/4700200.html
- https://mrxn.net/jswz/sangfor-osm-protocol-session-rce.html
- https://mrxn.net/jswz/sangfor-osm-system-portal_login-rce.html
