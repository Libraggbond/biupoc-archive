---
title: 智联云采 SRM2.0 /autologin 权限绕过漏洞
cve: ''
severity: 中危
type: 权限绕过
vendor: ''
product: 智联云采SRM2.0
published: '2024-10-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3E_eQ2GvaUufloJ7IfNDtlKWXBCwOOAEQz1OvLIeadowfav-bQKf7vXV5-muECNdNWVNPWM0isAaXNlDxoeHSFvGBvwF_Q3gqWpZPQ
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%99%BA%E4%BA%92%E8%81%94%E7%A7%91%E6%8A%80%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/%E6%99%BA%E8%81%94%E4%BA%91%E9%87%87SRM2.0%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3autologin%E8%BA%AB%E4%BB%BD%E8%AE%A4%E8%AF%81%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3154487.html
- https://cn-sec.com/archives/4145455.html
- https://cn-sec.com/archives/3131572.html
- https://git.masonliu.com/MasonLiu/Poc_Scanner/raw/commit/d73c6d3ef0e1f2a3969b75c015e79bf53cdc4c1d/poc/OA-Poc/SRM2.0-autologin-LoginBypass.yaml
- https://github.com/eeeeeeeeee-code/POC
- https://gitea.com/Run0nceEx/POC
---

# 智联云采 SRM2.0 /autologin 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3E_eQ2GvaUufloJ7IfNDtlKWXBCwOOAEQz1OvLIeadowfav-bQKf7vXV5-muECNdNWVNPWM0isAaXNlDxoeHSFvGBvwF_Q3gqWpZPQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：权限绕过
- **影响产品**：智联云采SRM2.0
- **收录日期**：2024-10-18
- **PoC 状态**：Not yet public

## 描述

智联云采是一款针对企业供应链管理难题及智能化转型升级需求而设计的解决方案，针对企业供应链管理难题，及智能化转型升级需求，智联云采依托人工智能、物联网、大数据、云等技术，通过软硬件系统化方案，帮助企业实现供应商关系管理和采购线上化、移动化、智能化，提升采购和协同效率，进而规避供需风险，强化供应链整合能力，构建企业利益共同体。&nbsp;智联云采 SRM2.0 autologin 接口代码逻辑存在缺陷，导致未授权的攻击者可以构造特殊绕过身份认证直接以管理员身份接管后台，造成信息泄露，使系统处于极不安全的状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%99%BA%E4%BA%92%E8%81%94%E7%A7%91%E6%8A%80%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/%E6%99%BA%E8%81%94%E4%BA%91%E9%87%87SRM2.0%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3autologin%E8%BA%AB%E4%BB%BD%E8%AE%A4%E8%AF%81%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3154487.html
- https://cn-sec.com/archives/4145455.html
- https://cn-sec.com/archives/3131572.html
- https://git.masonliu.com/MasonLiu/Poc_Scanner/raw/commit/d73c6d3ef0e1f2a3969b75c015e79bf53cdc4c1d/poc/OA-Poc/SRM2.0-autologin-LoginBypass.yaml
- https://github.com/eeeeeeeeee-code/POC
- https://gitea.com/Run0nceEx/POC
