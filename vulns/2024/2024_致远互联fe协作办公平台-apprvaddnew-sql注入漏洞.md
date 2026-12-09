---
title: 致远互联FE协作办公平台 apprvaddNew SQL注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: 致远
product: 致远互联FE协作办公平台
published: '2024-07-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Vc94pCHvcwFpRBG2jYWV7DPZnPfW5pNUNn28zIzZnUYwKRW0ozGai4UNcoF1mSB0deAjnRpUP669HTvYwrvdE-A23gRx7Ym_TMzEPl4aRYgip2vmUolX
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%87%B4%E8%BF%9COA/%E8%87%B4%E8%BF%9C%E4%BA%92%E8%81%94FE%E5%8D%8F%E4%BD%9C%E5%8A%9E%E5%85%AC%E5%B9%B3%E5%8F%B0apprvaddNew%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://adg.csdn.net/696f4c3f437a6b403369ee60.html
- https://cloud.tencent.com/developer/article/2443509
- https://cn-sec.com/archives/3027413.html
- https://github.com/adysec/POC/blob/main/wpoc/%E8%87%B4%E8%BF%9COA/%E8%87%B4%E8%BF%9C%E4%BA%92%E8%81%94FE%E5%8D%8F%E4%BD%9C%E5%8A%9E%E5%85%AC%E5%B9%B3%E5%8F%B0apprvaddNew%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2023-5715.html
- https://rivers.chaitin.cn/blog/cqorbt90lnec5jjuga3g
- https://github.com/zan8in/wy876-POC/blob/main/%E8%87%B4%E8%BF%9COA/%E8%87%B4%E8%BF%9C%E4%BA%92%E8%81%94FE%E5%8D%8F%E4%BD%9C%E5%8A%9E%E5%85%AC%E5%B9%B3%E5%8F%B0ncsubjass%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- http://16hangbo.com/jsrz/956.html
---

# 致远互联FE协作办公平台 apprvaddNew SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Vc94pCHvcwFpRBG2jYWV7DPZnPfW5pNUNn28zIzZnUYwKRW0ozGai4UNcoF1mSB0deAjnRpUP669HTvYwrvdE-A23gRx7Ym_TMzEPl4aRYgip2vmUolX) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：致远互联FE协作办公平台
- **收录日期**：2024-07-12
- **PoC 状态**：Not yet public

## 描述

致远互联FE协作办公平台中存在SQL注入漏洞，此漏洞是由于未充分验证用户输入apprvaddNew的数据所导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%87%B4%E8%BF%9COA/%E8%87%B4%E8%BF%9C%E4%BA%92%E8%81%94FE%E5%8D%8F%E4%BD%9C%E5%8A%9E%E5%85%AC%E5%B9%B3%E5%8F%B0apprvaddNew%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://adg.csdn.net/696f4c3f437a6b403369ee60.html
- https://cloud.tencent.com/developer/article/2443509
- https://cn-sec.com/archives/3027413.html
- https://github.com/adysec/POC/blob/main/wpoc/%E8%87%B4%E8%BF%9COA/%E8%87%B4%E8%BF%9C%E4%BA%92%E8%81%94FE%E5%8D%8F%E4%BD%9C%E5%8A%9E%E5%85%AC%E5%B9%B3%E5%8F%B0apprvaddNew%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2023-5715.html
- https://rivers.chaitin.cn/blog/cqorbt90lnec5jjuga3g
- https://github.com/zan8in/wy876-POC/blob/main/%E8%87%B4%E8%BF%9COA/%E8%87%B4%E8%BF%9C%E4%BA%92%E8%81%94FE%E5%8D%8F%E4%BD%9C%E5%8A%9E%E5%85%AC%E5%B9%B3%E5%8F%B0ncsubjass%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- http://16hangbo.com/jsrz/956.html
