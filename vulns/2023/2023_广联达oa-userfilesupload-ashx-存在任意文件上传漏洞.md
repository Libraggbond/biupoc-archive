---
title: 广联达OA /UserFilesUpload.ashx 存在任意文件上传漏洞
cve: ''
severity: 严重
type: 鉴权绕过
vendor: 广联达
product: 广联达OA
published: '2023-08-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pHinDD1qhIgD6ayrlHTu-fpdvk5KYXJgJG-8UXvvifScIOjuiGlFnx8Xv3YBhFU1IA2BQ7rWI2u6z7qE0AjBC2uHWqemN81Vy00GJ1NXfUIuN9mZnPN6eAWf0g
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E5%B9%BF%E8%81%94%E8%BE%BEOA/%E5%B9%BF%E8%81%94%E8%BE%BEOA%E5%89%8D%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://cn-sec.com/archives/2375219.html
- https://cn-sec.com/archives/3451974.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%B9%BF%E8%81%94%E8%BE%BEOA/%E5%B9%BF%E8%81%94%E8%BE%BEOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3do.asmx%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E5%86%99%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2023-4256.html
- https://cn-sec.com/archives/4099643.html
- https://stack.chaitin.com/techblog/detail/180
- https://github.com/OracleNep/GlodonScan/blob/main/main.py
---

# 广联达OA /UserFilesUpload.ashx 存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pHinDD1qhIgD6ayrlHTu-fpdvk5KYXJgJG-8UXvvifScIOjuiGlFnx8Xv3YBhFU1IA2BQ7rWI2u6z7qE0AjBC2uHWqemN81Vy00GJ1NXfUIuN9mZnPN6eAWf0g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：鉴权绕过
- **影响产品**：广联达OA
- **收录日期**：2023-08-19
- **PoC 状态**：Not yet public

## 描述

广联达OA 存在登录绕过漏洞，可结合任意文件上传漏洞获取服务器权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E5%B9%BF%E8%81%94%E8%BE%BEOA/%E5%B9%BF%E8%81%94%E8%BE%BEOA%E5%89%8D%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://cn-sec.com/archives/2375219.html
- https://cn-sec.com/archives/3451974.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%B9%BF%E8%81%94%E8%BE%BEOA/%E5%B9%BF%E8%81%94%E8%BE%BEOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3do.asmx%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E5%86%99%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2023-4256.html
- https://cn-sec.com/archives/4099643.html
- https://stack.chaitin.com/techblog/detail/180
- https://github.com/OracleNep/GlodonScan/blob/main/main.py
