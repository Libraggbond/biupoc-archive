---
title: 人大金仓数据库管理系统（KingbaseES）未授权远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: KingbaseES
published: '2024-09-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DvyHX9InDN6dOtseRig4YCYJphAW7OsM7CUY5VRMBQ6WzVV1OsnFStVeSRqWNHfELWjrKs3hfd8_Qem1_CD6kZwKJZtIiLCzp47d-0OjWhn4EKk0wvGlDG0SgiKbO1B4FaBZXASxo3ST1phfsw
references:
- https://zone.ci/aliyun/ali_nonvd/253353.html
- https://avd.aliyun.com/detail?id=AVD-2021-699099
- https://cn-sec.com/archives/1490979.html
- https://blog.csdn.net/weixin_52689941/article/details/143512006
- https://help.kingbase.com.cn/v8/PDF/%E9%87%91%E4%BB%93%E6%95%B0%E6%8D%AE%E5%BA%93%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FKingbaseES_V8%E7%89%88%E6%9C%AC%E8%AF%B4%E6%98%8E%E4%B9%A6.pdf
---

# 人大金仓数据库管理系统（KingbaseES）未授权远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DvyHX9InDN6dOtseRig4YCYJphAW7OsM7CUY5VRMBQ6WzVV1OsnFStVeSRqWNHfELWjrKs3hfd8_Qem1_CD6kZwKJZtIiLCzp47d-0OjWhn4EKk0wvGlDG0SgiKbO1B4FaBZXASxo3ST1phfsw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：KingbaseES
- **收录日期**：2024-09-03
- **PoC 状态**：Not yet public

## 描述

KingbaseES 数据库管理系统的 StartupPacket 模块在处理客户端连接初始化数据包时存在缓冲区溢出漏洞。当客户端发送包含多个键值对的初始化数据包，并启用压缩传输时，kciCommRecvBuffer 函数在解压过程中没有对数据长度进行有效校验，直接将数据写入 ZipBuffer 缓冲区，导致溢出。攻击者可以利用这个漏洞覆盖内存中的重要数据结构，控制程序执行流，实现远程代码执行。影响版本：KingbaseES_V009R001C001B0025KingbaseES_V009R001C001B0024KingbaseES_V008R006C008B0014KingbaseES_V008R006C008B0010KingbaseES_V008R006C007B0012

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zone.ci/aliyun/ali_nonvd/253353.html
- https://avd.aliyun.com/detail?id=AVD-2021-699099
- https://cn-sec.com/archives/1490979.html
- https://blog.csdn.net/weixin_52689941/article/details/143512006
- https://help.kingbase.com.cn/v8/PDF/%E9%87%91%E4%BB%93%E6%95%B0%E6%8D%AE%E5%BA%93%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FKingbaseES_V8%E7%89%88%E6%9C%AC%E8%AF%B4%E6%98%8E%E4%B9%A6.pdf
