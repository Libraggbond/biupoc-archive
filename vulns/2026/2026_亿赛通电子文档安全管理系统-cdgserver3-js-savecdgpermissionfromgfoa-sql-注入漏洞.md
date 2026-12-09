---
title: 亿赛通电子文档安全管理系统 /CDGServer3/js/../SaveCDGPermissionFromGFOA SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: ''
product: 亿赛通电子文档安全管理系统
published: '2026-01-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Moe12leWlEynb59WwjP66OZNh04DJH0quEZRqyzvljCT20Rb9q5-qolsn2I9OBqdbZYkmdNUkG22IH7c-mqviTowqFTs7MtRTJvdWo8yRhsXaH9WdCBRinnI14XDEeeY8cLr6B5IIQKplSxM0HsJS71Tegc3cV_vyHO9Xb6oCA
references:
- https://github.com/adminlove520/pocWiki/blob/main/%E4%BA%BF%E8%B5%9B%E9%80%9A-%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FSaveCDGPermissionFromGFOA%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A-%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FSaveCDGPermissionFromGFOA%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2816753.html
- https://cn-sec.com/archives/2799251.html
- https://cn-sec.com/archives/tag/savecdgpermissionfromgfoa
- https://github.com/Sec-Fork/POC-20240918
- https://www.mhtsec.com/745/
---

# 亿赛通电子文档安全管理系统 /CDGServer3/js/../SaveCDGPermissionFromGFOA SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Moe12leWlEynb59WwjP66OZNh04DJH0quEZRqyzvljCT20Rb9q5-qolsn2I9OBqdbZYkmdNUkG22IH7c-mqviTowqFTs7MtRTJvdWo8yRhsXaH9WdCBRinnI14XDEeeY8cLr6B5IIQKplSxM0HsJS71Tegc3cV_vyHO9Xb6oCA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：亿赛通电子文档安全管理系统
- **收录日期**：2026-01-05
- **PoC 状态**：Not yet public

## 描述

亿赛通电子文档安全管理系统是一款专为机关、金融及企事业单位设计的电子文档安全管理软件，提供全生命周期的数据保护。其 /CDGServer3/js/../SaveCDGPermissionFromGFOA 接口存在 SQL 注入漏洞，攻击者可以通过构造特定的 POST 请求，在 flowId 参数中注入恶意 SQL 代码，利用该漏洞对数据库执行任意 SQL 操作。攻击者可以通过注入 WAITFOR DELAY 命令，导致数据库响应时间延迟，从而确认 SQL 注入的成功。此漏洞可能导致数据库中的敏感信息泄露、篡改或删除，严重威胁系统的安全性和数据完整性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adminlove520/pocWiki/blob/main/%E4%BA%BF%E8%B5%9B%E9%80%9A-%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FSaveCDGPermissionFromGFOA%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A-%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FSaveCDGPermissionFromGFOA%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2816753.html
- https://cn-sec.com/archives/2799251.html
- https://cn-sec.com/archives/tag/savecdgpermissionfromgfoa
- https://github.com/Sec-Fork/POC-20240918
- https://www.mhtsec.com/745/
