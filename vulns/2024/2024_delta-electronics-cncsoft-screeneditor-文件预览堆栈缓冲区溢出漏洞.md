---
title: Delta Electronics CNCSoft ScreenEditor 文件预览堆栈缓冲区溢出漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: ''
product: CNCSoft ScreenEditor
published: '2024-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jx09YHKnD2alC05pS0W3NkJaHLuQbFJ3ARM27WYQsJbAoaccLBx4RWWZjy-9nFZK7d7jbKa9JDcSmvwMbusmXH152CMUqCp5rm-4pMh4j7oORnG6BIDVEOsF3p7bS_7cLqcKUyNN0UUE
references: []
---

# Delta Electronics CNCSoft ScreenEditor 文件预览堆栈缓冲区溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jx09YHKnD2alC05pS0W3NkJaHLuQbFJ3ARM27WYQsJbAoaccLBx4RWWZjy-9nFZK7d7jbKa9JDcSmvwMbusmXH152CMUqCp5rm-4pMh4j7oORnG6BIDVEOsF3p7bS_7cLqcKUyNN0UUE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：CNCSoft ScreenEditor
- **收录日期**：2024-03-14
- **PoC 状态**：Not yet public

## 描述

Delta Electronics CNCSoft ScreenEditor 模块存在堆栈缓冲区溢出漏洞. 该漏洞是由于在将用户提供的数据复制到固定长度的堆栈缓冲区之前，未对其长度进行正确验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
