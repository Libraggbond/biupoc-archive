---
title: 深信服运维安全管理系统 /fort/system;help/netConfig/del_net 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: 深信服
product: 深信服运维安全管理系统
published: '2026-03-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Wi0_ACKyyh7iIHwghcx6myIcAaUfHTncP-8i-aMo-_Ifiwg2XmLJ_PoG3YRZJj01U7W2uSsDTJFIcK7ouutaTYnE_55HeJoFwKWFgYQO8T0DQ1bBrlCq4SJkJlXkUeKhqdbv0of9iJiTToNMBY8lL_YdzQ
references:
- https://mrxn.net/jswz/sangfor_osm-netConfig-del_net-rce.html
- https://cn-sec.com/archives/5076960.html
- http://zone.ci/secarticles/wx/510846.html
- https://www.gm7.org/archives/47856
- https://mrxn.net/jswz/sangfor_osm-netConfig-del_route-rce.html
- https://mrxn.net/jswz/sangfor_osm-netConfig-change_net-rce.html
---

# 深信服运维安全管理系统 /fort/system;help/netConfig/del_net 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Wi0_ACKyyh7iIHwghcx6myIcAaUfHTncP-8i-aMo-_Ifiwg2XmLJ_PoG3YRZJj01U7W2uSsDTJFIcK7ouutaTYnE_55HeJoFwKWFgYQO8T0DQ1bBrlCq4SJkJlXkUeKhqdbv0of9iJiTToNMBY8lL_YdzQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：深信服运维安全管理系统
- **收录日期**：2026-03-27
- **PoC 状态**：Not yet public

## 描述

深信服运维安全管理系统（Sangfor Operation Security Management System）是深信服科技股份有限公司面向企业级用户推出的一体化运维安全管理平台，提供网络设备管理、服务器监控、安全审计、配置管理、故障诊断等核心功能，广泛应用于政府、金融、能源、教育等行业的IT基础设施运维场景。该产品 /fort/system;help/netConfig/del_net 接口存在命令执行漏洞，未经授权在服务器上执行恶意指令，获取服务器权限，进而控制整个系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/sangfor_osm-netConfig-del_net-rce.html
- https://cn-sec.com/archives/5076960.html
- http://zone.ci/secarticles/wx/510846.html
- https://www.gm7.org/archives/47856
- https://mrxn.net/jswz/sangfor_osm-netConfig-del_route-rce.html
- https://mrxn.net/jswz/sangfor_osm-netConfig-change_net-rce.html
