---
title: Cisco Meeting Server 信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: cisco
product: Cisco Meeting Server
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Rsm-OdlPUB3KOzXFGNWBl-aNvY2uT1VMNO2beWTK6oiSNkgJwa2ddpBFo3hqblDHO_S5MUnIC_PcLyzCU7aw5RN4
references:
- https://avd.aliyun.com/detail?id=AVD-2018-15446
- https://www.sxxdckj.com/cms/a/Cisco-Meeting-Server-xin-xi-xie-lou-lou-dong-CNVD-2024-45293.html
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=2793
- https://www.knowsafe.com/ti/info/0/990418
- https://zone.ci/aliyun/ali_nvd/159438.html
---

# Cisco Meeting Server 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Rsm-OdlPUB3KOzXFGNWBl-aNvY2uT1VMNO2beWTK6oiSNkgJwa2ddpBFo3hqblDHO_S5MUnIC_PcLyzCU7aw5RN4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Cisco Meeting Server
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

Cisco Meeting Server（Acano Conferencing Server）是美国思科（Cisco）公司的一套包含音频、视频的会议服务器软件。 Cisco Meeting Server存在信息泄露漏洞，该漏洞源于受影响设备的Web管理界面中敏感信息存储不当。经过身份验证的远程攻击者在受影响的系统上以明文形式查看敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2018-15446
- https://www.sxxdckj.com/cms/a/Cisco-Meeting-Server-xin-xi-xie-lou-lou-dong-CNVD-2024-45293.html
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=2793
- https://www.knowsafe.com/ti/info/0/990418
- https://zone.ci/aliyun/ali_nvd/159438.html
