---
title: tianti /tianti-module-admin/ueditor/controller.jsp 服务器端请求伪造漏洞
cve: ''
severity: 高危
type: 服务器端请求伪造
vendor: ''
product: tianti
published: '2026-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mPFoGS4IQVwSlCOw9nr6bE4oJ1Jj4K0juvKG_ToAkorGGIxIJ1Xop-dDjQjVYbAGIdjLstmbmT1tMmYXbxwnC1UXc78MqYYj9vyAI5V3Ygn4leb2ftxxayeKlxpe4cQz-Y7msrMYCcc
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/others/Ueditor-%E7%BC%96%E8%BE%91%E5%99%A8%E6%BC%8F%E6%B4%9E%E6%80%BB%E7%BB%93.md
- https://comate.baidu.com/zh/page/eikr354s6yz
- https://github.com/xujeff/tianti
- https://github.com/xujeff/tianti/issues/43
- https://cve.imfht.com/ti_screenshot/2025-09-02/webpage-2025-09-02T16-32-50.771Z-42e74cceafa9f2cc3a3a.pdf
---

# tianti /tianti-module-admin/ueditor/controller.jsp 服务器端请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mPFoGS4IQVwSlCOw9nr6bE4oJ1Jj4K0juvKG_ToAkorGGIxIJ1Xop-dDjQjVYbAGIdjLstmbmT1tMmYXbxwnC1UXc78MqYYj9vyAI5V3Ygn4leb2ftxxayeKlxpe4cQz-Y7msrMYCcc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：服务器端请求伪造
- **影响产品**：tianti
- **收录日期**：2026-04-03
- **PoC 状态**：Not yet public

## 描述

天梯 (tianti) 系统是一款企业级管理系统，广泛应用于企业内部管理、业务流程处理等场景。系统存在 UEditor 编辑器服务器端请求伪造 (SSRF) 漏洞，漏洞位于 /tianti-module-admin/ueditor/controller.jsp 接口，程序对 action=catchimage 抓取远程图片功能中的 source[] 参数未做有效的内网地址过滤、域名白名单校验及请求协议限制，攻击者可构造恶意外网或内网请求地址传入参数，诱导服务器发起任意 HTTP 请求。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/others/Ueditor-%E7%BC%96%E8%BE%91%E5%99%A8%E6%BC%8F%E6%B4%9E%E6%80%BB%E7%BB%93.md
- https://comate.baidu.com/zh/page/eikr354s6yz
- https://github.com/xujeff/tianti
- https://github.com/xujeff/tianti/issues/43
- https://cve.imfht.com/ti_screenshot/2025-09-02/webpage-2025-09-02T16-32-50.771Z-42e74cceafa9f2cc3a3a.pdf
