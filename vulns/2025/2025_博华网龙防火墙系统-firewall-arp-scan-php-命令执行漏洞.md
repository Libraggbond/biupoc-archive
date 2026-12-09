---
title: 博华网龙防火墙系统 /firewall/arp_scan.php 命令执行漏洞
cve: ''
severity: 高危
type: 命令执行
vendor: ''
product: 博华网龙防火墙系统
published: '2025-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fQcfjEbwANeN9KsD8TrKE5qgp8Q6uAvdFIsTNxMSXRawYu4sa6_4dVFz86SQa_DprOccsQ0ONU7kE3IGiqUnqbNHZc11LC5R-yYfneRTpVoN4helqE6hiX3O3a8i_uA6
references:
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2015-0105683
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E5%8D%9A%E5%8D%8E%E7%BD%91%E9%BE%99%E9%98%B2%E7%81%AB%E5%A2%99-cmd.php-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.zhousa.com/archives/79390.html
- https://www.gm7.org/archives/32778
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 博华网龙防火墙系统 /firewall/arp_scan.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fQcfjEbwANeN9KsD8TrKE5qgp8Q6uAvdFIsTNxMSXRawYu4sa6_4dVFz86SQa_DprOccsQ0ONU7kE3IGiqUnqbNHZc11LC5R-yYfneRTpVoN4helqE6hiX3O3a8i_uA6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：命令执行
- **影响产品**：博华网龙防火墙系统
- **收录日期**：2025-03-21
- **PoC 状态**：Not yet public

## 描述

博华网龙防火墙 NetLoong 系列产品是博华科技集十年网络安全行业经验与中科院计算所联合研制的新一代基于并行分流硬件处理技术的安全网关设备。博华网龙防火墙系统存在arp_scan 命令执行漏洞，攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个 web 服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2015-0105683
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E5%8D%9A%E5%8D%8E%E7%BD%91%E9%BE%99%E9%98%B2%E7%81%AB%E5%A2%99-cmd.php-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.zhousa.com/archives/79390.html
- https://www.gm7.org/archives/32778
- https://zhuanlan.zhihu.com/p/1932214870562047555
