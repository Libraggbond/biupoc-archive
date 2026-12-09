---
title: Kyan 网络监控设备 /license.php 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: Kyan
published: '2026-05-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/j3WRlTZME0NaWIMdRwJ13y6DH2LIgbzyVTrwNKh-DDbUDchnzTMzVth_BjikDLR6Er78bPead4yJuRvuft0R1HUdu55Fnbgq5WOH-_ae_sB5uQ
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/Kyan-%E7%BD%91%E7%BB%9C%E7%9B%91%E6%8E%A7%E8%AE%BE%E5%A4%87-license.php-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2021-2801.html
- https://blog.csdn.net/2401_84281720/article/details/138979532
- https://peiqi.wgpsec.org/wiki/iot/Kyan/Kyan%20%E7%BD%91%E7%BB%9C%E7%9B%91%E6%8E%A7%E8%AE%BE%E5%A4%87%20run.php%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.html
- https://avd.aliyun.com/detail?id=AVD-2021-895189
- https://www.saury.net/comprehensive/docs/page/34?nofilter=true&orderby=date
- https://cn-sec.com/archives/3896157.html
- https://update.nsfocus.com/update/listNewNfbDetail/v/ips7.0
- https://www.saury.net/poc-navigation
- https://cn-sec.com/archives/398270.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/README.md
---

# Kyan 网络监控设备 /license.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/j3WRlTZME0NaWIMdRwJ13y6DH2LIgbzyVTrwNKh-DDbUDchnzTMzVth_BjikDLR6Er78bPead4yJuRvuft0R1HUdu55Fnbgq5WOH-_ae_sB5uQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：Kyan
- **收录日期**：2026-05-22
- **PoC 状态**：Not yet public

## 描述

Kyan Network Monitoring Equipment（凯安网络监控设备）是凯安科技推出的专业网络监控管理平台，广泛应用于企业网络运维、服务器监控、流量分析等场景，为用户提供实时的网络状态监控和告警功能。该产品 /license.php 接口存在命令执行漏洞，攻击者可通过该漏洞在服务器端任意执行系统命令，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/Kyan-%E7%BD%91%E7%BB%9C%E7%9B%91%E6%8E%A7%E8%AE%BE%E5%A4%87-license.php-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2021-2801.html
- https://blog.csdn.net/2401_84281720/article/details/138979532
- https://peiqi.wgpsec.org/wiki/iot/Kyan/Kyan%20%E7%BD%91%E7%BB%9C%E7%9B%91%E6%8E%A7%E8%AE%BE%E5%A4%87%20run.php%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.html
- https://avd.aliyun.com/detail?id=AVD-2021-895189
- https://www.saury.net/comprehensive/docs/page/34?nofilter=true&orderby=date
- https://cn-sec.com/archives/3896157.html
- https://update.nsfocus.com/update/listNewNfbDetail/v/ips7.0
- https://www.saury.net/poc-navigation
- https://cn-sec.com/archives/398270.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/README.md
