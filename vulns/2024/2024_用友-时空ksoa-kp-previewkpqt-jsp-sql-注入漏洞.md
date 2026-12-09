---
title: 用友-时空KSOA /kp/PreviewKPQT.jsp SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 用友
product: 用友-时空KSOA
published: '2024-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HW_ziad3gDcbn_nlnNURCAPabahNdR4ROfJlaPWjBw9gVv6gu3VFTkAB6Xi4Mxd-OQ13raOTPCb58q5rY4zlyd5oj5pJykRO7mf68cpVKzbT
references:
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3PreviewKPQT.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3935356.html
- https://cn-sec.com/archives/3005447.html
- https://cn-sec.com/archives/3009743.html
- https://cn-sec.com/archives/2997650.html
- https://www.cnblogs.com/fengzun/articles/18335753
- http://wwlib.cn/index.php/artread/artid/14846.html
- https://git.masonliu.com/MasonLiu/Poc_Scanner/raw/branch/main/poc/OA-Poc/KSOA-PreviewKPQT-SQL.yaml
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3PreviewKPQT.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 用友-时空KSOA /kp/PreviewKPQT.jsp SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HW_ziad3gDcbn_nlnNURCAPabahNdR4ROfJlaPWjBw9gVv6gu3VFTkAB6Xi4Mxd-OQ13raOTPCb58q5rY4zlyd5oj5pJykRO7mf68cpVKzbT) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：用友-时空KSOA
- **收录日期**：2024-11-21
- **PoC 状态**：Not yet public

## 描述

用友时空 KSOA 是建立在 SOA 理念指导下研发的新一代产品，是根据流通企业前沿的 IT 需求推出的统一的IT基础架构，它可以让流通企业各个时期建立的 IT 系统之间彼此轻松对话。&nbsp;用友时空KSOA系统 /kp/PreviewKPQT.jsp接口处存在SQL注入漏洞，未经身份验证的远程攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3PreviewKPQT.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3935356.html
- https://cn-sec.com/archives/3005447.html
- https://cn-sec.com/archives/3009743.html
- https://cn-sec.com/archives/2997650.html
- https://www.cnblogs.com/fengzun/articles/18335753
- http://wwlib.cn/index.php/artread/artid/14846.html
- https://git.masonliu.com/MasonLiu/Poc_Scanner/raw/branch/main/poc/OA-Poc/KSOA-PreviewKPQT-SQL.yaml
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3PreviewKPQT.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
