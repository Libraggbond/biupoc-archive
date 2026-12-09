---
title: 通达OA存在URL跳转漏洞
cve: ''
severity: 低危
type: SSRF
vendor: 通达
product: 通达OA
published: '2024-02-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2PfGkgoxxQpBGsmP71Y0_jNayfvj2KWRXQw1mrx1IVIqJvVKQxys3T_mlEFyfwfD46ds9DAcXG8
references:
- https://www.ddpoc.com/DVB-2024-6254.html
---

# 通达OA存在URL跳转漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2PfGkgoxxQpBGsmP71Y0_jNayfvj2KWRXQw1mrx1IVIqJvVKQxys3T_mlEFyfwfD46ds9DAcXG8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：SSRF
- **影响产品**：通达OA
- **收录日期**：2024-02-27
- **PoC 状态**：Not yet public

## 描述

通达OA是由北京通达信科科技有限公司研发的一款通用型OA产品，涵盖了个人事务、行政办公、流程审批、知识管理、人力资源管理、组织机构管理等企业信息化管理功能。该系统存在URL跳转漏洞，过修改恶意站点的URL 值，攻击者可能成功发起网络钓鱼诈骗并窃取用户凭据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6254.html
