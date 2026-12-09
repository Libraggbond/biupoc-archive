---
title: 圣乔ERP uploadFile 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 圣乔ERP
published: '2025-01-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6ejqruIRiK2cxl61XsecJhsS_nJKqKVWc0aeMYGdYp_wktPcy9mRrLWGOkkP3FbsRuJ_UhYOji9NpGQEYnckUophwgvIxQ2F
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%9C%A3%E4%B9%94ERP/%E5%9C%A3%E4%B9%94ERP%E7%B3%BB%E7%BB%9FuploadFile%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://github.com/Nriver/wy876-POC
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/Ice-001/POC-eeeeeeeeee-code
- https://cn-sec.com/archives/3638342.html
- https://www.tutusec.com/category/nuclei%E6%8F%92%E4%BB%B6/page/9?orderby=comment_count
- https://github.com/hackoadmin/POC2
---

# 圣乔ERP uploadFile 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6ejqruIRiK2cxl61XsecJhsS_nJKqKVWc0aeMYGdYp_wktPcy9mRrLWGOkkP3FbsRuJ_UhYOji9NpGQEYnckUophwgvIxQ2F) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：圣乔ERP
- **收录日期**：2025-01-02
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%9C%A3%E4%B9%94ERP/%E5%9C%A3%E4%B9%94ERP%E7%B3%BB%E7%BB%9FuploadFile%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://github.com/Nriver/wy876-POC
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/Ice-001/POC-eeeeeeeeee-code
- https://cn-sec.com/archives/3638342.html
- https://www.tutusec.com/category/nuclei%E6%8F%92%E4%BB%B6/page/9?orderby=comment_count
- https://github.com/hackoadmin/POC2
