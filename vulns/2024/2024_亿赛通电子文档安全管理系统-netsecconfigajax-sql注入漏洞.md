---
title: 亿赛通电子文档安全管理系统 NetSecConfigAjax SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 亿赛通电子文档安全管理系统
published: '2024-07-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/huVwjIA8xM9Ys3RLTqUItHGuB_nBTjbHIVd9zmC70hcLvj949yj0K49gYVLphrdSI9p_44w8OEz4hoGey2vDEh6-i3hky2GkiGRp57NaNxOQ9PSspd3sXSmefxYsaf1_wbst
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FNetSecConfigAjax%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.nm.edu.cn/info/1024/1182.htm
- https://rivers.chaitin.cn/blog/cqq6vm10lnec5jjugl20
- https://www.ddpoc.com/DVB-2024-7580.html
- https://www.secevery.com/toBugInfo?id=1815577040406093826
- https://cn-sec.com/archives/2982958.html
- https://cn-sec.com/archives/2990568.html
- https://cn-sec.com/archives/3020891.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-25582
---

# 亿赛通电子文档安全管理系统 NetSecConfigAjax SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/huVwjIA8xM9Ys3RLTqUItHGuB_nBTjbHIVd9zmC70hcLvj949yj0K49gYVLphrdSI9p_44w8OEz4hoGey2vDEh6-i3hky2GkiGRp57NaNxOQ9PSspd3sXSmefxYsaf1_wbst) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：亿赛通电子文档安全管理系统
- **收录日期**：2024-07-19
- **PoC 状态**：Not yet public

## 描述

亿赛通电子文档安全管理系统的NetSecConfigAjax接口存在SQL注入漏洞。攻击者可以通过构造特定的POST请求，在state参数中注入恶意SQL代码，利用该漏洞对数据库执行任意SQL操作。该漏洞存在于/CDGServer3/NetSecConfigAjax;Service接口，攻击者可以通过注入WAITFOR DELAY命令，导致数据库响应时间延迟，从而确认SQL注入的成功。此漏洞可能导致数据库中的敏感信息泄露、篡改或删除，严重威胁系统的安全性和数据完整性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FNetSecConfigAjax%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.nm.edu.cn/info/1024/1182.htm
- https://rivers.chaitin.cn/blog/cqq6vm10lnec5jjugl20
- https://www.ddpoc.com/DVB-2024-7580.html
- https://www.secevery.com/toBugInfo?id=1815577040406093826
- https://cn-sec.com/archives/2982958.html
- https://cn-sec.com/archives/2990568.html
- https://cn-sec.com/archives/3020891.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-25582
