---
title: B-LINK AC1900 V1.0.2 接口set_cmd存在未授权RCE
cve: ''
severity: 严重
type: 命令注入
vendor: ''
product: B-LINK AC1900 V1.0.2
published: '2025-04-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IbQD2jZrHwjgRdKIN1aGuV1ZgZgPG7clYEHT72AHPCkCIKR6XUUDo7NBZkQjVHY8DoRHcVaUeBDH6cETvSE7086IMPbEPSZQcTgO77k3fQ
references:
- https://www.ddpoc.com/DVB-2025-9053.html
- https://cn-sec.com/archives/3937752.html
- https://www.gm7.org/archives/26778
- https://www.hzon.com/securityStudies/safety/88816948872945665.html
- https://www.gm7.org/archives/32778
- https://vuldb.com/?id.296599
- https://github.com/advisories/GHSA-6fj4-vx3m-g726
- https://www.sentinelone.com/vulnerability-database/cve-2025-1608/
---

# B-LINK AC1900 V1.0.2 接口set_cmd存在未授权RCE

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IbQD2jZrHwjgRdKIN1aGuV1ZgZgPG7clYEHT72AHPCkCIKR6XUUDo7NBZkQjVHY8DoRHcVaUeBDH6cETvSE7086IMPbEPSZQcTgO77k3fQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令注入
- **影响产品**：B-LINK AC1900 V1.0.2
- **收录日期**：2025-04-07
- **PoC 状态**：Not yet public

## 描述

B-LINK AC1900 V1.0.2 版本的 set_cmd接口存在未授权远程代码执行（RCE）漏洞，攻击者可通过构造恶意请求绕过身份验证，直接向该接口发送特制参数（如命令注入 payload），从而在设备上以 root权限执行任意命令。此漏洞可能源于对用户输入过滤不严或接口鉴权缺失，影响设备安全性，建议用户检查固件更新或临时禁用远程管理功能缓解风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9053.html
- https://cn-sec.com/archives/3937752.html
- https://www.gm7.org/archives/26778
- https://www.hzon.com/securityStudies/safety/88816948872945665.html
- https://www.gm7.org/archives/32778
- https://vuldb.com/?id.296599
- https://github.com/advisories/GHSA-6fj4-vx3m-g726
- https://www.sentinelone.com/vulnerability-database/cve-2025-1608/
