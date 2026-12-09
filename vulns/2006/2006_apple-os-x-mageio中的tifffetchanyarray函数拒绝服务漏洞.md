---
title: Apple OS X mageIO中的TIFFFetchAnyArray函数拒绝服务漏洞
cve: ''
severity: 低危
type: 未授权访问
vendor: apple
product: Apple OS X
published: '2006-07-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_0aEopHqXFM3ELWgkT7EMdejK54KW2Viw5EQeZz5lc4EDXCVDbRwi5PE3LlTOt-dDYDviXjBok2my2V7BBRmiCkFJte-fX8F9zVCMuT9iuDZN402MTLXd5ihUg
references:
- https://stack.chaitin.com/vuldb/detail/680e8fbd-9f53-44ff-8ee5-3963c4a7603e
---

# Apple OS X mageIO中的TIFFFetchAnyArray函数拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_0aEopHqXFM3ELWgkT7EMdejK54KW2Viw5EQeZz5lc4EDXCVDbRwi5PE3LlTOt-dDYDviXjBok2my2V7BBRmiCkFJte-fX8F9zVCMuT9iuDZN402MTLXd5ihUg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：未授权访问
- **影响产品**：Apple OS X
- **收录日期**：2006-07-07
- **PoC 状态**：Not yet public

## 描述

Apple OS X 10.4.7及之前版本的ImageIO中的TIFFFetchAnyArray函数可以使远程用户协助式攻击者借助可能触发空指针解引用的，TIFF图像中的无效 tag值，引起拒绝服务(应用程序崩溃)。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/680e8fbd-9f53-44ff-8ee5-3963c4a7603e
