---
title: 科拓全智能停车收费系统T_SellFrom.aspx存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 科拓全智能停车收费系统
published: '2025-03-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4XUc-vLku1DDY12UMy-QJUCzl17qLFRbxe0zzJLttzu9awHC2Os5d4GkxMIMEl3jOpWUaID9Om0C34Kfs8r_IkWeCCFTWlFDW7Et8xVxvyc7gO2Hs1ZshDnBjA4o_k8Z
references:
- https://www.ddpoc.com/DVB-2025-9011.html
- https://cn-sec.com/archives/3986575.html
- https://cn-sec.com/archives/3925132.html
- https://bdziyi.com/54553/
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-08429
- https://avd.aliyun.com/detail?id=AVD-2024-1739824
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
---

# 科拓全智能停车收费系统T_SellFrom.aspx存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4XUc-vLku1DDY12UMy-QJUCzl17qLFRbxe0zzJLttzu9awHC2Os5d4GkxMIMEl3jOpWUaID9Om0C34Kfs8r_IkWeCCFTWlFDW7Et8xVxvyc7gO2Hs1ZshDnBjA4o_k8Z) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：科拓全智能停车收费系统
- **收录日期**：2025-03-26
- **PoC 状态**：Not yet public

## 描述

科拓全智能停车收费系统是科拓股份针对商业业态停车场提供的停车收费管理解决方案，结合车牌视频识别技术和移动支付技术，为商业停车场提供具有突出优势的“智能硬件+管理平台+应用系统”一站式解决方案，能够切实满足商业业态停车场运营管理的特定需求。科拓全智能停车收费系统的T_SellFrom.aspx页面存在SQL注入漏洞，攻击者可通过构造恶意请求参数，利用未经过滤的用户输入直接拼接至数据库查询语句中，从而执行任意SQL命令，可能导致敏感数据泄露、数据库信息篡改或服务器权限沦陷，严重威胁系统及用户数据安全。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9011.html
- https://cn-sec.com/archives/3986575.html
- https://cn-sec.com/archives/3925132.html
- https://bdziyi.com/54553/
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-08429
- https://avd.aliyun.com/detail?id=AVD-2024-1739824
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
