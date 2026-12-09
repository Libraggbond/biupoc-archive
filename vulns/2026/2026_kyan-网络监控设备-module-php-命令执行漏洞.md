---
title: Kyan 网络监控设备 /module.php 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: Kyan网络监控设备
published: '2026-05-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CdfPtewTxinvGw3SAuOopPhaFA095vDQ3Ie6HOraA0oeyR9FVvpqpVFS9cThUcHUeLQ5DjayGAMmE95VU8zQ-VGPOKrhPo5xbEct9hxkGBzZ
references:
- https://www.saury.net/1617.html
- https://www.ddpoc.com/DVB-2021-2802.html
- https://cn-sec.com/archives/3858342.html
- https://peiqi.wgpsec.org/wiki/iot/Kyan/Kyan%20%E7%BD%91%E7%BB%9C%E7%9B%91%E6%8E%A7%E8%AE%BE%E5%A4%87%20module.php%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/Kyan-%E7%BD%91%E7%BB%9C%E7%9B%91%E6%8E%A7%E8%AE%BE%E5%A4%87-module.php-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
---

# Kyan 网络监控设备 /module.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CdfPtewTxinvGw3SAuOopPhaFA095vDQ3Ie6HOraA0oeyR9FVvpqpVFS9cThUcHUeLQ5DjayGAMmE95VU8zQ-VGPOKrhPo5xbEct9hxkGBzZ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：Kyan网络监控设备
- **收录日期**：2026-05-22
- **PoC 状态**：Not yet public

## 描述

Kyan Network Monitoring Equipment（凯安网络监控设备）是凯安科技推出的专业网络监控管理平台，广泛应用于企业网络运维、服务器监控、流量分析等场景，为用户提供实时的网络状态监控和告警功能。该产品 /module.php 接口存在命令执行漏洞，攻击者可通过该漏洞在服务器端任意执行系统命令，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.saury.net/1617.html
- https://www.ddpoc.com/DVB-2021-2802.html
- https://cn-sec.com/archives/3858342.html
- https://peiqi.wgpsec.org/wiki/iot/Kyan/Kyan%20%E7%BD%91%E7%BB%9C%E7%9B%91%E6%8E%A7%E8%AE%BE%E5%A4%87%20module.php%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/Kyan-%E7%BD%91%E7%BB%9C%E7%9B%91%E6%8E%A7%E8%AE%BE%E5%A4%87-module.php-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
