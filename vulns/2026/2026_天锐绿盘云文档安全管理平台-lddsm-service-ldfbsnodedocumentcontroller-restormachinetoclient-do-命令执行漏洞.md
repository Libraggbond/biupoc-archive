---
title: 天锐绿盘云文档安全管理平台/lddsm/service/../ldfbsnodeDocumentController/restorMachineToClient.do 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: 天锐绿盾
product: 天锐绿盘云文档安全管理平台
published: '2026-02-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4P8ii1r6e1ZF57pmU6jFjLGwqWktYuYcMCa4nTaoPVoRy28SZdE2wllrYB5HjwoQYnnVueQ6XK0b2WlDyAFH_wFjF1lNW6S1A7g8xwcWER3Gy_lYHR0uSsv9inLazPsuygvli4GnnHM_lbXcBUzzICTfaz5P6HlnvfBM_xp_u106h9tsbrzgObyruAty4WnQ7IsZ1_cppQYsaRU
references:
- https://www.gm7.org/archives/32778
- https://www.cnblogs.com/hacktwohub/p/19876657
- https://cn-sec.com/archives/4797589.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%98%E4%BA%91%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%98%E4%BA%91%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86uploadFolder%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://www.gm7.org/archives/23162
---

# 天锐绿盘云文档安全管理平台/lddsm/service/../ldfbsnodeDocumentController/restorMachineToClient.do 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4P8ii1r6e1ZF57pmU6jFjLGwqWktYuYcMCa4nTaoPVoRy28SZdE2wllrYB5HjwoQYnnVueQ6XK0b2WlDyAFH_wFjF1lNW6S1A7g8xwcWER3Gy_lYHR0uSsv9inLazPsuygvli4GnnHM_lbXcBUzzICTfaz5P6HlnvfBM_xp_u106h9tsbrzgObyruAty4WnQ7IsZ1_cppQYsaRU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：天锐绿盘云文档安全管理平台
- **收录日期**：2026-02-25
- **PoC 状态**：Not yet public

## 描述

天锐绿盘云文档安全管理平台在 /lddsm/service/../ldfbsnodeDocumentController/restorMachineToClient.do 接口存在命令执行漏洞。该接口在处理 diskMatch 参数时存在不安全的反序列化问题，攻击者可构造包含恶意类型（如 JdbcRowSetImpl）的 JSON 数据，通过 JNDI 注入触发远程类加载，从而实现远程代码执行。同时接口路径存在目录穿越特征（../），可能绕过部分访问控制策略。攻击者无需复杂权限即可通过构造特定请求在服务器端执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.gm7.org/archives/32778
- https://www.cnblogs.com/hacktwohub/p/19876657
- https://cn-sec.com/archives/4797589.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%98%E4%BA%91%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%98%E4%BA%91%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86uploadFolder%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://www.gm7.org/archives/23162
