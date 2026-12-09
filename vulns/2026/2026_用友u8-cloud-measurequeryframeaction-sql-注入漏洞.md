---
title: 用友U8 Cloud MeasureQueryFrameAction SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: 用友
product: 用友U8 Cloud
published: '2026-07-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bOOl7ksL35UwtWciIT-Nuf_yez91XCpYVzAKIcoMgq5545C6ax1Gu8EBK7cVQIbAxXcQ3f-b1EEOzwVGlfKlGpEPqNLvjkXHvxc_iRi23xo
references:
- https://cn-sec.com/archives/3005833.html
- https://xxhglzx.ayit.edu.cn/info/1019/1269.htm
- https://cn-sec.com/archives/3172548.html
- https://github.com/0day404/HV-2024-POC/blob/main/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MeasQueryConditionFrameAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3097192.html
- https://www.sudun.com/ask/93928.html
- https://cn-sec.com/archives/2946704.html
- https://cn-sec.com/archives/3003249.html
- https://security.yonyou.com/#/patchInfo?identifier=5eb402abcec648f8afe964d423491c4e
---

# 用友U8 Cloud MeasureQueryFrameAction SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bOOl7ksL35UwtWciIT-Nuf_yez91XCpYVzAKIcoMgq5545C6ax1Gu8EBK7cVQIbAxXcQ3f-b1EEOzwVGlfKlGpEPqNLvjkXHvxc_iRi23xo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：用友U8 Cloud
- **收录日期**：2026-07-20
- **PoC 状态**：Not yet public

## 描述

用友U8 Cloud是一款面向成长型企业的云ERP管理系统，提供财务、供应链、生产制造等核心企业管理功能。其MeasureQueryFrameAction接口在处理TableSelectedID参数时，未对用户输入进行充分的过滤和验证，导致存在SQL注入漏洞。攻击者可通过构造恶意的TableSelectedID参数，向数据库注入并执行任意SQL语句，从而窃取、篡改或删除数据库中的敏感业务数据，对企业核心运营数据安全构成严重威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3005833.html
- https://xxhglzx.ayit.edu.cn/info/1019/1269.htm
- https://cn-sec.com/archives/3172548.html
- https://github.com/0day404/HV-2024-POC/blob/main/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MeasQueryConditionFrameAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3097192.html
- https://www.sudun.com/ask/93928.html
- https://cn-sec.com/archives/2946704.html
- https://cn-sec.com/archives/3003249.html
- https://security.yonyou.com/#/patchInfo?identifier=5eb402abcec648f8afe964d423491c4e
