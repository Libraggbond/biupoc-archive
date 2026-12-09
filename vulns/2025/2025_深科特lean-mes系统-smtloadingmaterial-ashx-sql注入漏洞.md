---
title: 深科特LEAN MES系统 SMTLoadingMaterial.ashx SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 深科特
product: 深科特LEAN MES系统
published: '2025-01-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/b_v-jYW3QKVCaZsbq0mPtQPZ_kv1nVTRyL2_IeO9Pa1HokxIojfjVDfgzc-IDYTWAfsqSd7Sjth0tUaQtesDqNx1eqL2kRviSHkGs1gXQtOIDXY0Ho93jTDb
references:
- https://www.ddpoc.com/DVB-2025-8693.html
- https://cn-sec.com/archives/3843986.html
- https://cn-sec.com/archives/3603427.html
- https://cn-sec.com/archives/tag/smtloadingmaterial
- https://www.gm7.org/archives/101065
- https://mrxn.net/jswz/lean-mes-SMTLoadingMaterial-sqli.html
- https://cn-sec.com/archives/5225191.html
- https://www.gm7.org/archives/58291
- https://mrxn.net/record/202603
---

# 深科特LEAN MES系统 SMTLoadingMaterial.ashx SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/b_v-jYW3QKVCaZsbq0mPtQPZ_kv1nVTRyL2_IeO9Pa1HokxIojfjVDfgzc-IDYTWAfsqSd7Sjth0tUaQtesDqNx1eqL2kRviSHkGs1gXQtOIDXY0Ho93jTDb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：深科特LEAN MES系统
- **收录日期**：2025-01-07
- **PoC 状态**：Not yet public

## 描述

深圳市深科特信息技术有限公司是ASMPT集团全资子公司，可为制造企业提供以MOM精益制造运营管理系统(MES专业版、MES渠道版、MES云平台)为核心，同时提供WMS(仓库管理系统)、APS(高级排程系统)、电子货架、AGV小车、立体仓库及智能工厂软硬件一站式解决方案。深科特LEANMES系统 SMTLoadingMaterial.ashx 接口存在SQL注入漏洞，未经身份验证的恶意攻击者利用 SQL注入漏洞获取数据库中的信息（例如管理员后台密码、站点用户个人信息）之外，攻击者甚至可以在高权限下向服务器写入命令，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-8693.html
- https://cn-sec.com/archives/3843986.html
- https://cn-sec.com/archives/3603427.html
- https://cn-sec.com/archives/tag/smtloadingmaterial
- https://www.gm7.org/archives/101065
- https://mrxn.net/jswz/lean-mes-SMTLoadingMaterial-sqli.html
- https://cn-sec.com/archives/5225191.html
- https://www.gm7.org/archives/58291
- https://mrxn.net/record/202603
