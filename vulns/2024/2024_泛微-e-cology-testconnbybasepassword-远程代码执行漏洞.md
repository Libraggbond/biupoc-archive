---
title: 泛微 e-cology testConnByBasePassword 远程代码执行漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: 泛微
product: 泛微ec ology
published: '2024-08-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/C1n4Bp16fiChuhVNYM_DZRQVuNszLyymmYQUyDLvL0MiXOQDB12HsOZIgNKVmQE8uzNKyre9kNfDanj0XZaLvUkLiUWzHXS4Yzw_FZgUgT_IhPK3bYy7WU0f
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-cology-v10%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.anquanke.com/post/id/187110
- https://cloud.tencent.com/developer/article/2446961
- https://www.secevery.com/toBugInfo?id=1825717811528507394
- https://blog.csdn.net/dell8/article/details/151459261
- https://cn-sec.com/archives/3084271.html
- https://www.ihonker.com/thread-29947-1-1.html
---

# 泛微 e-cology testConnByBasePassword 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/C1n4Bp16fiChuhVNYM_DZRQVuNszLyymmYQUyDLvL0MiXOQDB12HsOZIgNKVmQE8uzNKyre9kNfDanj0XZaLvUkLiUWzHXS4Yzw_FZgUgT_IhPK3bYy7WU0f) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：泛微ec ology
- **收录日期**：2024-08-20
- **PoC 状态**：Not yet public

## 描述

泛微e-cology存在远程代码执行漏洞，此漏洞是由于testConnByBasePassword接口未充分验证用户输入的数据所导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-cology-v10%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.anquanke.com/post/id/187110
- https://cloud.tencent.com/developer/article/2446961
- https://www.secevery.com/toBugInfo?id=1825717811528507394
- https://blog.csdn.net/dell8/article/details/151459261
- https://cn-sec.com/archives/3084271.html
- https://www.ihonker.com/thread-29947-1-1.html
