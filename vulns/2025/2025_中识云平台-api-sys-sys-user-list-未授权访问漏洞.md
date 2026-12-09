---
title: 中识云平台 /api/sys/sys_user_list 未授权访问漏洞
cve: ''
severity: 严重
type: 未授权访问,信息泄露,HW-2023,HW-2025
vendor: ''
product: 中识云平台
published: '2025-07-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fG3HpYz_A9j7OrieXUDlwK1TP8PKTtHXFDyhHEjyBVPVyt63Hn-S5Jh5WEQIS3kft1WfFOpaSgJZkE2mrqMyXvCIwQRn9knaeQfokVdDBm66yYcZ1w
references:
- https://nosec.org/m/share/5896.html
- https://security.zone.ci/secarticles/wx/475166.html
- https://www.ddpoc.com/DVB-2025-7892.html
- https://cn-sec.com/archives/4255748.html
- https://www.gm7.org/archives/32778
- https://security.zone.ci/e/tags/?tagname=%E4%B8%AD%E8%AF%86%E4%BA%91%E5%B9%B3%E5%8F%B0
- https://cn-sec.com/archives/4250042.html
---

# 中识云平台 /api/sys/sys_user_list 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fG3HpYz_A9j7OrieXUDlwK1TP8PKTtHXFDyhHEjyBVPVyt63Hn-S5Jh5WEQIS3kft1WfFOpaSgJZkE2mrqMyXvCIwQRn9knaeQfokVdDBm66yYcZ1w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问,信息泄露,HW-2023,HW-2025
- **影响产品**：中识云平台
- **收录日期**：2025-07-15
- **PoC 状态**：Not yet public

## 描述

中识科技工业级团队具备丰富的行业积累和落地服务经验，推出了全系列软件和硬件产品，覆盖公共安全、社区、办公楼宇、学校、园区、医院、商超、工厂等全场景的行业解决方案。中识门禁管理云平台的 /api/sys/sys_user_list 接口存在未授权访问漏洞，攻击者可通过该漏洞获取所有用户的用户名和密码信息，从而攻击整个系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nosec.org/m/share/5896.html
- https://security.zone.ci/secarticles/wx/475166.html
- https://www.ddpoc.com/DVB-2025-7892.html
- https://cn-sec.com/archives/4255748.html
- https://www.gm7.org/archives/32778
- https://security.zone.ci/e/tags/?tagname=%E4%B8%AD%E8%AF%86%E4%BA%91%E5%B9%B3%E5%8F%B0
- https://cn-sec.com/archives/4250042.html
