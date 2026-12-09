---
title: 通达OA /export/doimport 接口存在远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: 通达
product: 通达OA
published: '2023-06-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1yUThw8YoqiQtvu2X4kwQZCihR8yBQv_LF1VkuX1yOpIAamt31-4pfrqPfYGs1ZjZHYFjleSRToTPSct47Mzg-1w7m4WTHoiMcTm5sbXlH0j8LgVkJUMfgA
references:
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
---

# 通达OA /export/doimport 接口存在远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1yUThw8YoqiQtvu2X4kwQZCihR8yBQv_LF1VkuX1yOpIAamt31-4pfrqPfYGs1ZjZHYFjleSRToTPSct47Mzg-1w7m4WTHoiMcTm5sbXlH0j8LgVkJUMfgA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：通达OA
- **收录日期**：2023-06-12
- **PoC 状态**：Not yet public

## 描述

通达OA办公系统是由北京通达信科科技有限公司开发的一款简洁实用的协同办公OA系统。通达OA 11.7版本的export/Doimport方法的frm_file参数存在反序列化漏洞，结合代码执行的利用链，可以直接获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
