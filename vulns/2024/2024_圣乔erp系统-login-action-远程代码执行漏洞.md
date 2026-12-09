---
title: 圣乔ERP系统 login.action 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: 圣乔ERP系统
published: '2024-12-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/t4HM8p7-pGPQ9MxxL1UYLLXzpNZxs8yGrVLYRufL7CIacP0JpMXAbA6zf1HZHmiG8MNbdQPGBo8ftMVR594rAnxYOSxhBxNO0w1Pn4hWMq8
references:
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E5%9C%A3%E4%B9%94ERP/%E5%9C%A3%E4%B9%94ERP%E7%B3%BB%E7%BB%9Flogin.action%E5%AD%98%E5%9C%A8Struts2%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3500436.html
- https://download.csdn.net/blog/column/10118303/144054473
- https://www.ddpoc.com/DVB-2024-8508.html
- https://github.com/Nriver/wy876-POC
- https://blog.csdn.net/idhalashao/category_12836759.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%9C%A3%E4%B9%94ERP/%E5%9C%A3%E4%B9%94ERP%E7%B3%BB%E7%BB%9FdownloadFile.action%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3590465.html
- https://github.com/Sec-Fork/POC-20250106
---

# 圣乔ERP系统 login.action 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/t4HM8p7-pGPQ9MxxL1UYLLXzpNZxs8yGrVLYRufL7CIacP0JpMXAbA6zf1HZHmiG8MNbdQPGBo8ftMVR594rAnxYOSxhBxNO0w1Pn4hWMq8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：圣乔ERP系统
- **收录日期**：2024-12-25
- **PoC 状态**：Not yet public

## 描述

远程命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Sec-Fork/POC-20250106/blob/main/%E5%9C%A3%E4%B9%94ERP/%E5%9C%A3%E4%B9%94ERP%E7%B3%BB%E7%BB%9Flogin.action%E5%AD%98%E5%9C%A8Struts2%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3500436.html
- https://download.csdn.net/blog/column/10118303/144054473
- https://www.ddpoc.com/DVB-2024-8508.html
- https://github.com/Nriver/wy876-POC
- https://blog.csdn.net/idhalashao/category_12836759.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%9C%A3%E4%B9%94ERP/%E5%9C%A3%E4%B9%94ERP%E7%B3%BB%E7%BB%9FdownloadFile.action%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3590465.html
- https://github.com/Sec-Fork/POC-20250106
