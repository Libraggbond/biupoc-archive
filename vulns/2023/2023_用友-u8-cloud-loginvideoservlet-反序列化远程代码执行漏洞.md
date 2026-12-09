---
title: 用友 U8 Cloud LoginVideoServlet 反序列化远程代码执行漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: 用友
product: 用友U8 Cloud
published: '2023-10-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QSUXCNiG5pzOjI0WmHgU50spAvhZ99jdXYG9PK8h9nXeelusPoxQLYWmuo7F_-2vWlAcSrkpBU13REnH36qopsU80KNS42FBG_2Q97LMahZBswI2q_BXscWQ0EnnhCtz2w
references:
- https://stack.chaitin.com/vuldb/detail/8f2ce9a8-99bf-470f-aba1-d39f2cf6ac4f
- https://stack.chaitin.com/tool/detail/1245
- http://security.zone.ci/aliyun/ali_highrisk/10777.html
- https://download.xray.cool/vul/453vul.pdf
- https://blog.csdn.net/weixin_43567873/article/details/138276664
- https://zone.ci/e/tags/?tagname=u8cloud
- https://cn-sec.com/archives/2337564.html
---

# 用友 U8 Cloud LoginVideoServlet 反序列化远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QSUXCNiG5pzOjI0WmHgU50spAvhZ99jdXYG9PK8h9nXeelusPoxQLYWmuo7F_-2vWlAcSrkpBU13REnH36qopsU80KNS42FBG_2Q97LMahZBswI2q_BXscWQ0EnnhCtz2w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：用友U8 Cloud
- **收录日期**：2023-10-19
- **PoC 状态**：Not yet public

## 描述

用友 U8 Cloud 存在反序列化漏洞，攻击者可通过LoginVideoServlet接口发送恶意数据包，利用反序列化数据包，达到命令执行的效果，导致系统被攻击与控制

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/8f2ce9a8-99bf-470f-aba1-d39f2cf6ac4f
- https://stack.chaitin.com/tool/detail/1245
- http://security.zone.ci/aliyun/ali_highrisk/10777.html
- https://download.xray.cool/vul/453vul.pdf
- https://blog.csdn.net/weixin_43567873/article/details/138276664
- https://zone.ci/e/tags/?tagname=u8cloud
- https://cn-sec.com/archives/2337564.html
