---
title: 九佳易管理系统 PrivilegedCodeDestroy SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 九佳易管理系统
published: '2026-03-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1OmCP7gY7HAh2-5TnVtsPuNTWtFjt7LzHfwjJ6JILyMK3OuePhM7toAtf9NbS4B8JrBe96wUe8XbRUUG5HneHzDD-u68wBEXWYDcg4aC1li-tBtmIPY
references:
- https://mrxn.net/jswz/a8erp-Interface-licx-PrivilegedCodeDestroy-sqli.html
- https://zhuanlan.zhihu.com/p/1990942848875528611
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
- https://avd.aliyun.com/detail?id=AVD-2021-899492
- https://mrxn.net/tag/SQL%E6%B3%A8%E5%85%A5
---

# 九佳易管理系统 PrivilegedCodeDestroy SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1OmCP7gY7HAh2-5TnVtsPuNTWtFjt7LzHfwjJ6JILyMK3OuePhM7toAtf9NbS4B8JrBe96wUe8XbRUUG5HneHzDD-u68wBEXWYDcg4aC1li-tBtmIPY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：九佳易管理系统
- **收录日期**：2026-03-02
- **PoC 状态**：Not yet public

## 描述

九佳易管理系统中的 PrivilegedCodeDestroy.ashx通用处理程序接口存在SQL注入漏洞，由于接口未对客户端传入的关键参数进行严格的输入校验、参数化处理或特殊字符转义，攻击者可通过构造恶意的 SQL语句片段注入到请求参数中

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/a8erp-Interface-licx-PrivilegedCodeDestroy-sqli.html
- https://zhuanlan.zhihu.com/p/1990942848875528611
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
- https://avd.aliyun.com/detail?id=AVD-2021-899492
- https://mrxn.net/tag/SQL%E6%B3%A8%E5%85%A5
