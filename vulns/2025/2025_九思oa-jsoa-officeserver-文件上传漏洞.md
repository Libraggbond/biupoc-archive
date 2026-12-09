---
title: 九思OA /jsoa/OfficeServer 文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: 九思
product: 九思OA
published: '2025-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xB8jq_pjsZr0O8k9p7xV9riFVxSTOhak_BMqRFGy0_SjxWlF3h3nZsgXjcdj5zTsjePw4dlNmm573cISUmwLFYWOmIMEaatQkA
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E4%B9%9D%E6%80%9DOA/%E4%B9%9D%E6%80%9DOA%E7%B3%BB%E7%BB%9Fupload_l.jsp%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3003237.html
- https://www.ddpoc.com/DVB-2023-5797.html
- https://github.com/szjr123/JiusiOAExploitTool
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B9%9D%E6%80%9DOA/%E4%B9%9D%E6%80%9DOA%E6%8E%A5%E5%8F%A3dl.jsp%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
---

# 九思OA /jsoa/OfficeServer 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xB8jq_pjsZr0O8k9p7xV9riFVxSTOhak_BMqRFGy0_SjxWlF3h3nZsgXjcdj5zTsjePw4dlNmm573cISUmwLFYWOmIMEaatQkA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：九思OA
- **收录日期**：2025-11-21
- **PoC 状态**：Not yet public

## 描述

九思OA的/jsoa/OfficeServer接口存在文件上传漏洞，支持路径穿越。攻击者可通过构造请求绕过文件类型限制，上传JSP恶意脚本文件，最终通过固定路径访问恶意文件，实现远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E4%B9%9D%E6%80%9DOA/%E4%B9%9D%E6%80%9DOA%E7%B3%BB%E7%BB%9Fupload_l.jsp%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3003237.html
- https://www.ddpoc.com/DVB-2023-5797.html
- https://github.com/szjr123/JiusiOAExploitTool
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B9%9D%E6%80%9DOA/%E4%B9%9D%E6%80%9DOA%E6%8E%A5%E5%8F%A3dl.jsp%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
