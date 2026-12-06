unified_mode true
property :path, String, name_property: true
property :message, String, required: true
default_action :create
action :create do
  file new_resource.path do
    content "#{new_resource.message}\n"
    mode '0644'
    action :create
  end
end
