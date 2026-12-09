---
title: 蓝凌EIS sFormRender.aspx存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: landray
product: 蓝凌EIS智慧协同平台
published: '2025-07-14 16:38:18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qqNxRbB5ERJOL2FsJ3efKwnNQLkdk3nLZ-YC1Az0jP-yRN-NBDkCRCbJtrb1cLHFubNvNvlXIBuTqRtdMyOUFfxsevhyKRj_gC8
references:
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0UniformEntry.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-19181).md
- https://blog.csdn.net/qq_36618918/article/details/135485555
- https://mrxn.net/jswz/landray-eis-fl_define_edit-sqli.html
- https://xsx.tw/exploit/3430/
- https://cn-sec.com/archives/3899405.html
- https://www.cnblogs.com/0neOr2eR0/p/18723789
- https://www.ddpoc.com/DVB-2023-5373.html
- https://cn-sec.com/archives/2467382.html
---

# 蓝凌EIS sFormRender.aspx存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qqNxRbB5ERJOL2FsJ3efKwnNQLkdk3nLZ-YC1Az0jP-yRN-NBDkCRCbJtrb1cLHFubNvNvlXIBuTqRtdMyOUFfxsevhyKRj_gC8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：蓝凌EIS智慧协同平台
- **收录日期**：2025-07-14 16:38:18
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0UniformEntry.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-19181).md
- https://blog.csdn.net/qq_36618918/article/details/135485555
- https://mrxn.net/jswz/landray-eis-fl_define_edit-sqli.html
- https://xsx.tw/exploit/3430/
- https://cn-sec.com/archives/3899405.html
- https://www.cnblogs.com/0neOr2eR0/p/18723789
- https://www.ddpoc.com/DVB-2023-5373.html
- https://cn-sec.com/archives/2467382.html
