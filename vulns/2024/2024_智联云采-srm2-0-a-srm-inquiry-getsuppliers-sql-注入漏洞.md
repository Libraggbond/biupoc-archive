---
title: 智联云采 SRM2.0 /a/srm/inquiry/getSuppliers SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 智联云采
published: '2024-11-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SSMlC7jp4QQsdn-kUNTzyGM26UhFze_mJj7FnyeIj47Z3dbve9yW1HTVZr5I0MQNIM3fI5Wa3SVCWGj9bjdxeiHube82n3MmH0J9djmK6x5bkMPk4uryGI_vpg
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E6%99%BA%E4%BA%92%E8%81%94%E7%A7%91%E6%8A%80%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/SRM%E6%99%BA%E8%81%94%E4%BA%91%E9%87%87%E7%B3%BB%E7%BB%9FgetSuppliers%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3414630.html
- https://blog.csdn.net/mashiro_hibiki/article/details/144032790
- https://www.secevery.com/toBugInfo?id=1858456344703320066
- https://blog.csdn.net/user_hs/article/details/143063377
- https://github.com/adysec/POC/blob/main/wpoc/%E6%99%BA%E4%BA%92%E8%81%94%E7%A7%91%E6%8A%80%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/%E6%99%BA%E8%81%94%E4%BA%91%E9%87%87testService%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3355531.html
- https://ddpoc.com/DVB-2024-8480.html
---

# 智联云采 SRM2.0 /a/srm/inquiry/getSuppliers SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SSMlC7jp4QQsdn-kUNTzyGM26UhFze_mJj7FnyeIj47Z3dbve9yW1HTVZr5I0MQNIM3fI5Wa3SVCWGj9bjdxeiHube82n3MmH0J9djmK6x5bkMPk4uryGI_vpg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：智联云采
- **收录日期**：2024-11-29
- **PoC 状态**：Not yet public

## 描述

智联云采 SRM2.0是一款针对企业供应链采购管理难题及数字化转型需求，智联云采依托人工智能、物联网、大数据、云等前沿技术，沉淀产品系统化方案，帮助企业实现战略寻源更具预测性，供应商管理更具前瞻性，采购执行更具自动性，进而让企业采购高效执行，缩短供应周期及提高周转频次；维护良好的供应关系获取更高性价比的货源，构建利益共同体。&nbsp;智联云采/adpweb/static/..;/a/srm/inquiry/getSuppliers接口处存在SQL注入漏洞，未经身份认证的攻击者可获取用户名密码等敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E6%99%BA%E4%BA%92%E8%81%94%E7%A7%91%E6%8A%80%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/SRM%E6%99%BA%E8%81%94%E4%BA%91%E9%87%87%E7%B3%BB%E7%BB%9FgetSuppliers%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3414630.html
- https://blog.csdn.net/mashiro_hibiki/article/details/144032790
- https://www.secevery.com/toBugInfo?id=1858456344703320066
- https://blog.csdn.net/user_hs/article/details/143063377
- https://github.com/adysec/POC/blob/main/wpoc/%E6%99%BA%E4%BA%92%E8%81%94%E7%A7%91%E6%8A%80%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/%E6%99%BA%E8%81%94%E4%BA%91%E9%87%87testService%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3355531.html
- https://ddpoc.com/DVB-2024-8480.html
